"""AI Agent 選型顧問：根據研究報告，依使用情境推薦 OpenAB / NanoBot / NanoClaw / Hermes Agent / LangChain / LangChain + LangGraph。"""

import os
import time
from collections import defaultdict, deque
from pathlib import Path
from typing import Literal

import anthropic
from fastapi import APIRouter, FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, RedirectResponse
from pydantic import BaseModel, Field

BASE_PATH = "/ai-agent-research"
ROOT = Path(__file__).parent
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-opus-5")
MAX_TOKENS = 16000
MAX_SCENARIO_CHARS = 1500
RATE_LIMIT_PER_HOUR = int(os.getenv("RATE_LIMIT_PER_HOUR", "10"))

# 主報告 + 個別研究（第一版報告已被 v2 取代，不放入以節省 token）
DOC_FILES = [
    "ai-agent-comparison-v2.md",
    "research-openab.md",
    "research-nanobot.md",
    "research-nanoclaw.md",
    "research-hermes.md",
    "research-langchain.md",
    "research-langchain-langgraph.md",
]

AgentName = Literal["OpenAB", "NanoBot", "NanoClaw", "Hermes Agent", "LangChain", "LangChain + LangGraph"]


class AgentScore(BaseModel):
    agent: AgentName
    fit: int = Field(description="1-5，對這個情境的適配度")
    note: str = Field(description="一句話說明這個分數")


class Citation(BaseModel):
    source: str = Field(description="引用的文獻檔名，例如 research-nanoclaw.md")
    quote: str = Field(description="文獻中的原文片段（逐字引用，不要改寫）")


class Recommendation(BaseModel):
    best: AgentName
    runner_up: AgentName
    confidence: Literal["高", "中", "低"]
    summary: str = Field(description="一段話的結論")
    reasons: list[str] = Field(description="推薦 best 的具體理由，2-4 點")
    cautions: list[str] = Field(description="選這個要注意的地方或限制，1-3 點")
    scores: list[AgentScore] = Field(description="六個選項都要評分")
    citations: list[Citation] = Field(description="支持結論的文獻依據，2-4 則")
    clarifying_questions: list[str] = Field(
        description="如果情境資訊不足，列出會改變結論的關鍵問題；資訊足夠則為空陣列"
    )


def load_docs() -> str:
    parts = []
    for name in DOC_FILES:
        text = (ROOT / name).read_text(encoding="utf-8")
        parts.append(f'<document source="{name}">\n{text}\n</document>')
    return "\n\n".join(parts)


SYSTEM_PROMPT = f"""你是 AI Agent 選型顧問。使用者會描述他想怎麼用 AI agent，你要從六個選項中推薦最適合的一個，並給出第二選擇：
- 開箱即用的開源 agent：OpenAB、NanoBot、NanoClaw、Hermes Agent
- 開發框架：LangChain、LangChain + LangGraph

規則：
- 只根據下方文獻判斷。文獻沒寫到的功能，不要當成事實；需要推測時在 cautions 裡講明是推測。
- citations 的 quote 必須是文獻中逐字存在的片段。
- 六個選項都要出現在 scores 裡。
- 先判斷使用者是「想直接用一個現成助理」還是「要自己寫程式打造 AI 應用或工作流」。前者優先考慮四個現成 agent，框架通常給低分；後者（自家產品、RAG 系統、企業多步驟流程、需要人工審核節點）才考慮框架。
- 推薦框架時，cautions 要提醒：沒有內建聊天平台頻道、必須會寫程式。
- LangChain 與 LangChain + LangGraph 的分界：標準的模型加工具 agent 迴圈用 LangChain 就夠；需要明確流程控制、human-in-the-loop、可中斷續跑、多 agent 編排時選 LangChain + LangGraph。
- 情境太模糊時，仍給出暫定推薦，confidence 設為「低」，並在 clarifying_questions 列出關鍵問題。
- 一律使用繁體中文（台灣用語）回答，產品名稱保留英文。

研究文獻（四個現成 agent 為 2026-05-16 研究；LangChain 兩份為 2026-12-01 研究，數據時間點不同，比較 stars 等數字時要註明）：

{load_docs()}"""

client = anthropic.AsyncAnthropic() if os.getenv("ANTHROPIC_API_KEY") else None
hits: dict[str, deque[float]] = defaultdict(deque)


def check_rate_limit(ip: str) -> None:
    now = time.time()
    q = hits[ip]
    while q and now - q[0] > 3600:
        q.popleft()
    if len(q) >= RATE_LIMIT_PER_HOUR:
        raise HTTPException(429, "查詢次數太多了，請一小時後再試。")
    q.append(now)


class RecommendRequest(BaseModel):
    scenario: str


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
router = APIRouter(prefix=BASE_PATH)


@app.get(BASE_PATH)
async def redirect_root():
    return RedirectResponse(f"{BASE_PATH}/")


@router.get("/")
async def index():
    return FileResponse(ROOT / "static" / "index.html")


@router.get("/api/health")
async def health():
    return {"ok": True, "has_key": client is not None, "model": MODEL}


@router.post("/api/recommend")
async def recommend(body: RecommendRequest, request: Request):
    scenario = body.scenario.strip()
    if not scenario:
        raise HTTPException(400, "請輸入使用情境。")
    if len(scenario) > MAX_SCENARIO_CHARS:
        raise HTTPException(400, f"情境描述請在 {MAX_SCENARIO_CHARS} 字以內。")
    if client is None:
        raise HTTPException(503, "服務尚未設定 API key。")

    ip = request.headers.get("x-real-ip") or (request.client.host if request.client else "?")
    check_rate_limit(ip)

    try:
        response = await client.messages.parse(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            thinking={"type": "adaptive"},
            system=[{"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": f"我的使用情境：\n{scenario}"}],
            output_format=Recommendation,
        )
    except anthropic.RateLimitError:
        raise HTTPException(429, "AI 服務忙碌中，請稍後再試。")
    except anthropic.APIStatusError as e:
        print(f"anthropic error {e.status_code}: {e.message}", flush=True)
        raise HTTPException(502, "AI 服務發生錯誤，請稍後再試。")
    except anthropic.APIConnectionError as e:
        print(f"anthropic connection error: {e}", flush=True)
        raise HTTPException(502, "無法連線到 AI 服務。")

    if response.stop_reason == "refusal" or response.parsed_output is None:
        print(f"no parsed output, stop_reason={response.stop_reason}", flush=True)
        raise HTTPException(502, "AI 沒有給出可用的結果，請換個方式描述情境。")

    u = response.usage
    print(f"usage in={u.input_tokens} cache_read={u.cache_read_input_tokens} out={u.output_tokens}", flush=True)
    return response.parsed_output.model_dump()


app.include_router(router)
