# LangChain 研究報告

> 研究日期：2026-12-01（數據取自 GitHub API 與 docs.langchain.com 官方文件）
> 定位提醒：LangChain 是**開發框架**，不是開箱即用的聊天 agent。跟 OpenAB / NanoBot / NanoClaw / Hermes Agent 不同，它沒有內建任何通訊平台頻道，要自己寫程式組出 agent。

## 基本資訊

| 項目 | 數值 |
|------|------|
| Repo | langchain-ai/langchain |
| Stars | 150,188 |
| Forks | 25,215 |
| Open Issues | 795 |
| 建立日期 | 2022-10-17 |
| 最後 Push | 2026-11-30 |
| 主要語言 | Python（另有 JS/TS 版 langchain-ai/langchainjs，18,380 stars） |
| 授權 | MIT License |
| 描述 | "The agent engineering platform." |
| 開發公司 | LangChain Inc |
| 近期版本 | langchain-core 1.8.5、langchain-anthropic 1.7.13（皆 2026-11-25） |

## 1. 核心功能

官方 README 的定位：

> LangChain is a framework for building agents and LLM-powered applications. It helps you chain together interoperable components and third-party integrations to simplify AI application development — all while future-proofing decisions as the underlying technology evolves.

- **`create_agent`** — 官方文件："LangChain provides `create_agent`: a minimal, highly configurable harness. The harness is everything around the model loop: the prompt, the tools, and any middleware that shapes behavior."
- **標準模型介面** — 官方文件："Use one interface for chat models, embeddings, and more across providers. Switch models with minimal code changes and keep your application portable as requirements evolve." 支援 OpenAI、Anthropic、Google 等多家供應商（`init_chat_model("openai:gpt-5.5")` 一行切換）
- **Middleware 客製化** — 官方文件："Middleware is the primitive for customization: each piece handles one concern, hooks into the agent loop at the right moment, and composes freely with any other." 可加 guardrails、retries、routing、tool policy
- **大量整合** — README："drawing from LangChain's vast library of integrations with model providers, tools, vector stores, retrievers, and more"
- **RAG 元件** — embeddings、vector stores、retrievers、text splitters（langchain-text-splitters 套件）都是標準元件
- **串流** — 官方文件："Use streaming to surface intermediate messages and tool activity as they happen."
- **對話持久化** — 官方文件："Persisting conversation history with `thread_id` requires the agent to be configured with a checkpointer." 本機要自己傳 `checkpointer=InMemorySaver()`
- **建在 LangGraph 之上** — 官方文件："LangChain's agents are built on top of LangGraph. This allows us to take advantage of LangGraph's durable execution, human-in-the-loop support, persistence, and more."
- **可觀測性** — 搭配 LangSmith："Inspect traces, tool calls, state transitions, and latency in one place."

### 內建（prebuilt）middleware 摘錄

- **Tool error** — 工具拋例外時轉成模型看得到的錯誤訊息，讓模型重試，不讓 agent 整個中斷
- **Shell 執行** — 三種執行策略：`HostExecutionPolicy`（預設，完整主機權限）、`DockerExecutionPolicy`（每次執行開獨立 Docker container，隔離較強）、`CodexSandboxExecutionPolicy`（借用 Codex CLI 沙盒）
- **Filesystem middleware**
- **SubAgentMiddleware** — 掛子 agent，可用自己寫的 LangGraph graph 當子 agent

## 2. 頻道/平台支援

| 平台 | 支援狀態 |
|------|----------|
| Telegram / WhatsApp / Discord / Slack / LINE / 微信 等 | ❌ 無內建頻道，需自行用各平台 SDK 串接 |
| 自建 Web / API 服務 | ✅ 本身就是函式庫，可嵌入 FastAPI 等任何 Python 服務 |

說明：官方 README 與文件都沒有提到任何聊天平台 gateway。想做 Telegram bot，要自己寫 bot 程式再呼叫 LangChain agent。

## 3. 部署方式

### 安裝
```bash
uv add langchain      # 或 pip install langchain
```

### 部署路徑
- **自架**：當成一般 Python 函式庫，跟著你的應用程式一起部署（VPS、Docker、K8s 都行）
- **LangSmith Deployment**（官方付費平台）："Deploy and scale agents with a purpose-built platform for long-running, stateful workflows"

### 使用門檻
- 必須會寫 Python（或 TypeScript），沒有安裝精靈、沒有設定檔就能跑的現成 bot
- 不寫程式的使用者無法直接使用

## 4. 特殊/獨有能力

- **生態系最大** — 150K stars、25K forks，是六個研究對象中社群最大者；整合套件涵蓋模型、向量資料庫、工具
- **模型可攜性** — README："Swap models in and out as your engineering team experiments to find the best choice for your application's needs."
- **抽象層可選** — README："Work at the level of abstraction that suits your needs — from high-level chains for quick starts to low-level components for fine-grained control."
- **Deep Agents** — 官方推薦的上層套件："a higher-level package built on LangChain for agents that have built-in capabilities for common usage patterns such as planning, subagents, file system usage, and more."
- **免費課程** — LangChain Academy 提供官方免費課程，學習資源豐富

## 5. 活躍度數據

| 指標 | 數值 |
|------|------|
| Stars | 150,188 |
| Forks | 25,215 |
| Open Issues | 795 |
| 專案年齡 | 約 4 年 1 個月（2022-10 起） |
| Release 頻率 | 多個子套件分開發版，2026-11-23 ~ 11-25 期間就有 langchain-core、langchain-anthropic、langchain-text-splitters 三個版本 |

## 6. 技術架構

- 語言：Python 為主，另有 LangChain.js
- 模組化套件：`langchain`（agent / create_agent）、`langchain-core`（核心抽象）、`langchain-<provider>`（各家模型整合，如 langchain-anthropic）、`langchain-text-splitters`
- Agent 執行底層是 LangGraph（狀態、checkpointer、串流都來自 LangGraph）

## 適合 / 不適合

- ✅ 開發者要在自己的產品裡加 AI 功能（RAG 問答、客服機器人、內部工具）
- ✅ 需要頻繁切換或比較不同模型供應商
- ✅ 標準的「模型 + 工具」agent 迴圈就夠用，不需要複雜流程控制
- ❌ 想要裝好就能在 Telegram / WhatsApp 聊天的個人助理（要自己寫頻道串接）
- ❌ 不會寫程式的使用者
- ⚠️ 需要明確分支、多步驟流程、人工審核節點時，應直接用 LangGraph 寫（見 research-langchain-langgraph.md）

## 原始引用

- https://github.com/langchain-ai/langchain （README，2026-12-01 擷取）
- https://docs.langchain.com/oss/python/langchain/overview
- https://docs.langchain.com/oss/python/langchain/agents
- https://docs.langchain.com/oss/python/langchain/middleware/built-in
- GitHub API `repos/langchain-ai/langchain`（stars / forks / issues / 日期）
