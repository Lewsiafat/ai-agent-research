# LangChain + LangGraph 研究報告

> 研究日期：2026-12-01（數據取自 GitHub API 與 docs.langchain.com 官方文件）
> 定位提醒：這個組合是**開發框架**，不是開箱即用的聊天 agent。LangGraph 負責流程編排與狀態，LangChain 提供模型、工具、RAG 等整合元件。沒有內建任何通訊平台頻道。

## 基本資訊

| 項目 | LangGraph | LangChain |
|------|-----------|-----------|
| Repo | langchain-ai/langgraph | langchain-ai/langchain |
| Stars | 45,620 | 150,188 |
| Forks | 7,900 | 25,215 |
| Open Issues | 511 | 795 |
| 建立日期 | 2023-08-09 | 2022-10-17 |
| 最後 Push | 2026-11-30 | 2026-11-30 |
| 主要語言 | Python（JS 版 langgraphjs 3,433 stars） | Python |
| 授權 | MIT | MIT |
| 近期版本 | 1.2.24（2026-11-20） | langchain-core 1.8.5（2026-11-25） |
| 描述 | "Low-level orchestration framework for building stateful agents." | "The agent engineering platform." |

## 1. 核心功能

LangGraph README 的定位：

> LangGraph is a low-level orchestration framework for building, managing, and deploying long-running, stateful agents.

官方文件："It does not abstract prompts or force a fixed agent architecture." 以及 "Use LangGraph when you need explicit control over state and control flow."

LangGraph 提供（官方文件 Capabilities）：
- **確定性與 agentic 步驟混用** — "Combine hand-coded nodes with model-driven nodes in one graph."
- **持久化（Persistence）** — "Checkpoint state and resume after failures or pauses."
- **Durable execution** — README："Build agents that persist through failures and can run for extended periods, automatically resuming from exactly where they left off."
- **Human-in-the-loop** — "Pause execution, inspect or edit state, then continue."
- **記憶** — "Short-term thread state and longer-term memory across sessions."
- **串流** — "Stream tokens, state updates, and other events as the graph runs."
- **子圖（subgraphs）、分支（branching）** — 官方 Guides 列出的設計模式

LangChain 在組合中負責：
- 標準模型介面（多家供應商一行切換）
- 工具、向量資料庫、retriever 等整合
- `create_agent` 與 middleware，可當作 graph 裡的一個節點或子 agent（SubAgentMiddleware 也能反過來掛 LangGraph graph 當子 agent）

兩者關係（官方說法）：
- "LangChain's agents are built on top of LangGraph."
- "LangGraph is built by LangChain Inc, the creators of LangChain, but can be used without LangChain."

## 2. 頻道/平台支援

| 平台 | 支援狀態 |
|------|----------|
| Telegram / WhatsApp / Discord / Slack / LINE / 微信 等 | ❌ 無內建頻道，需自行串接 |
| 自建 Web / API 服務 | ✅ 函式庫可嵌入任何 Python 服務；或用 LangSmith Agent Server 對外提供 API |

## 3. 部署方式

### 安裝
```bash
pip install -U langgraph langchain
```

### 部署路徑（官方 Deploy agents 文件）
1. **自己嵌入應用程式** — 當一般 Python 函式庫部署在 VPS / Docker / K8s（需要自備 checkpointer 儲存，例如資料庫）
2. **Cloud** — "Fully managed by LangChain on AWS, Azure, and GCP." 需要 LangSmith **Plus plan 以上**
3. **Hybrid** — "LangChain-managed control plane with Agent Servers and their data plane in your infrastructure."
4. **Self-hosted with control plane** — 在自己的 Kubernetes 跑，需要 **Enterprise plan**
5. **Standalone server** — "Deploy Agent Server with Docker, Compose, or Kubernetes. Bring your own PostgreSQL, Redis, and LangSmith license; no control plane."

### 使用門檻
- 必須會寫 Python，且要理解 graph / state / node / edge 的概念，學習曲線比單用 LangChain 陡
- 官方 Agent Server 部署方案除了 Cloud 都要自備 PostgreSQL、Redis，部分方案需付費授權

## 4. 特殊/獨有能力

- **生產級案例** — README："Trusted by companies shaping the future of agents – including Klarna, Replit, Elastic, and more"
- **流程可控性** — 六個研究對象中唯一以「graph 明確定義每一步」為核心設計，適合需要稽核、審批、重試邏輯的企業流程
- **人工審核中斷點** — 可以在任一步暫停、讓人檢查或修改 state 再繼續
- **故障恢復** — checkpoint 讓長時間任務中斷後從原處繼續
- **設計來源** — "LangGraph is inspired by Pregel and Apache Beam. The public interface draws inspiration from NetworkX."
- **LangSmith Studio** — 視覺化原型與除錯（LangSmith 產品）
- **Deep Agents** — 建在 LangGraph 上的高階套件："for agents that can plan, use subagents, and leverage file systems for complex tasks."

## 5. 活躍度數據

| 指標 | LangGraph |
|------|-----------|
| Stars | 45,620 |
| Forks | 7,900 |
| Open Issues | 511 |
| 專案年齡 | 約 3 年 4 個月（2023-08 起） |
| Release 頻率 | 很高：1.2.23（2026-11-19）、1.2.24（2026-11-20）連兩天發版 |

## 6. 技術架構

- 核心抽象：`StateGraph`（狀態 schema + 節點 + 邊）、checkpointer（持久化）、interrupt（human-in-the-loop）
- 執行模型受 Pregel 啟發：一步一步推進 state，每步可 checkpoint
- 與 LangChain 分工：LangGraph = runtime / 編排；LangChain = 元件與整合；Deep Agents = 上層 harness

## 適合 / 不適合

- ✅ 企業內部的多步驟 AI 工作流（例如：審件 → 查資料 → 人工核准 → 寄出）
- ✅ 需要 human-in-the-loop 審核、可中斷續跑、長時間執行的 agent
- ✅ 多 agent 系統，需要精確控制誰在何時做什麼
- ✅ 要把 agent 做成自家產品或 SaaS 的開發團隊
- ❌ 想要裝好就能聊天的個人助理
- ❌ 不會寫程式的使用者
- ⚠️ 簡單的單一 agent 加工具，單用 LangChain 的 `create_agent` 就夠，不必上 LangGraph

## 原始引用

- https://github.com/langchain-ai/langgraph （README，2026-12-01 擷取）
- https://docs.langchain.com/oss/python/langgraph/overview
- https://docs.langchain.com/oss/python/concepts/products
- https://docs.langchain.com/langsmith/deployments
- GitHub API `repos/langchain-ai/langgraph`、`repos/langchain-ai/langgraphjs`
