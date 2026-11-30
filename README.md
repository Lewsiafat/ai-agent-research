# AI Agent Research Reports

> 研究日期：2026-05-16
> 研究方法：4 個 Opus 4.7 研究員各自獨立研究一個專案，再由 Opus Synthesizer 整合

## 研究對象

| Agent | GitHub | 語言 | Stars |
|-------|--------|------|-------|
| OpenAB | [openabdev/openab](https://github.com/openabdev/openab) | Rust | 467 |
| NanoBot | [HKUDS/nanobot](https://github.com/HKUDS/nanobot) | Python | 42K |
| NanoClaw | [nanocoai/nanoclaw](https://github.com/nanocoai/nanoclaw) | TypeScript | 29K |
| Hermes Agent | [nousresearch/hermes-agent](https://github.com/nousresearch/hermes-agent) | Python | 152K |
| LangChain（框架） | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | Python | 150K |
| LangGraph（框架） | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Python | 46K |

> LangChain / LangGraph 於 2026-12-01 補充研究，屬於開發框架而非開箱即用的 agent。

## 檔案說明

- `ai-agent-comparison-v2.md` — **主報告**（4 份原始研究整合版）
- `ai-agent-comparison-report.md` — 第一版報告（單一 agent 產出）
- `research-openab.md` — OpenAB 個別研究報告
- `research-nanobot.md` — NanoBot 個別研究報告
- `research-nanoclaw.md` — NanoClaw 個別研究報告
- `research-hermes.md` — Hermes Agent 個別研究報告
- `research-langchain.md` — LangChain 研究報告
- `research-langchain-langgraph.md` — LangChain + LangGraph 組合研究報告

## 快速結論

- **Hermes Agent** — 功能最全，152K stars，自我成長能力，200+ LLM 提供者
- **NanoBot** — 香港大學出品，輕量易用，中國平台全覆蓋（微信/飛書/QQ/釘釘）
- **NanoClaw** — 容器安全隔離，iMessage 唯一支援，高 fork 率代表深度參與
- **OpenAB** — Rust ACP 橋接器，連接 Discord/Slack 到 IDE Agent，K8s 原生部署
- **LangChain** — 生態系最大的開發框架，標準模型介面 + 大量整合，適合在自家產品加 AI
- **LangChain + LangGraph** — 可控的 stateful 工作流，human-in-the-loop、可中斷續跑，適合企業多步驟流程

## AI 選型顧問

把這些報告變成互動工具：輸入你的使用情境，AI 根據上述文獻推薦最適合的 agent，附適配度評分與原文引用。

- 線上版：https://lewsi.ddns.net/ai-agent-research/
- 本機：`uv venv && uv pip install -r requirements.txt && ANTHROPIC_API_KEY=... .venv/bin/uvicorn main:app --port 10042`
