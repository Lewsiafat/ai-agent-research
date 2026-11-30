# ai-agent-research

研究報告 repo + AI 選型顧問：使用者輸入使用情境，Claude 根據報告推薦 OpenAB / NanoBot / NanoClaw / Hermes Agent / LangChain / LangChain + LangGraph 其中一個。

## 開發

```bash
uv venv && uv pip install -r requirements.txt
ANTHROPIC_API_KEY=... .venv/bin/uvicorn main:app --port 10042
# http://localhost:10042/ai-agent-research/
```

## 架構

- `main.py` — FastAPI。啟動時把 v2 主報告 + 4 份個別研究塞進 system prompt（prompt caching），`/api/recommend` 用 `messages.parse` 回傳結構化 `Recommendation`
- `static/index.html` — 單檔前端（warm editorial、深色預設），內含範例情境與一份預先寫好的範例結果
- `*.md` — 研究文獻本體（`research-langchain*.md` 為 2026-12-01 補充，其餘 2026-05-16）；新增選項時要同步改 `DOC_FILES`、`AgentName`、前端 SAMPLE.scores；`ai-agent-comparison-report.md`（v1）不送進 prompt

## 環境變數（VPS `.env`）

- `ANTHROPIC_API_KEY` — 必要，沒有時 `/api/recommend` 回 503
- `ANTHROPIC_MODEL` — 預設 `claude-opus-5`
- `RATE_LIMIT_PER_HOUR` — 每 IP 每小時次數，預設 10

## 部署

- lewsi.ddns.net，port 10042，`/srv/projects/ai-agent-research/`
- https://lewsi.ddns.net/ai-agent-research/
- push main → GitHub Actions → git pull、uv 安裝、systemd restart

## 注意

- 文獻更新後要 restart service（system prompt 在啟動時讀入）
- rate limit 是 in-memory，restart 會歸零
- repo 是 public，`.env` 已在 .gitignore
