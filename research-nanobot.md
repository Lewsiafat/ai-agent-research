# NanoBot 研究報告

## 基本資訊

| 項目 | 數值 |
|------|------|
| Stars | 42,546 |
| Forks | 7,474 |
| Watchers | 202 |
| Open Issues | 281 (total) |
| 建立日期 | 2026-02-01 |
| 最後 Push | 2026-05-15 |
| 主要語言 | Python (也含 TypeScript, JavaScript, Shell, Dockerfile, HTML, CSS) |
| 授權 | MIT License |
| 描述 | "The Ultra-Lightweight Personal AI Agent" — 開源、極輕量的個人 AI 代理 |
| PyPI 套件名 | nanobot-ai |
| Python 要求 | >= 3.11 |

## 1. 核心功能

- **極輕量代理迴圈** — 訊息從聊天平台進入，LLM 決定何時需要工具，記憶或技能僅在需要時注入為上下文
- **多頻道整合** — 支援 11+ 通訊平台（見下方）
- **多 LLM 提供者** — 支援 15+ LLM 供應商（OpenAI, Anthropic, DeepSeek, Gemini, 本地模型等）
- **MCP (Model Context Protocol) 支援** — 多 MCP 伺服器、SSE 支援、自訂驗證標頭、資源和提示暴露為工具
- **Dream 記憶系統** — 兩階段記憶系統：token-based 上下文壓縮 + 技能發現學習
- **目標追蹤** — `/goal` 命令設定長期目標，可見的多步驟進度
- **排程任務** — 自然語言 cron 排程
- **多模態支援** — 圖片、語音、影片
- **Web 搜尋** — 內建網頁搜尋整合
- **長時間運行任務** — 穩定的長時間 agent 行為
- **串流推理** — 回答前展示推理過程 (streaming reasoning)
- **模型預設** — 可儲存的模型預設配置
- **OpenAI 相容 API** — 可作為 OpenAI API 相容伺服器運行
- **Jinja2 回應模板** — 可自訂回應格式
- **Langfuse 可觀測性** — 整合 Langfuse 進行監控
- **生命週期 hooks** — 可組合的代理生命週期鉤子
- **Session 歷史** — `/history` 命令回放、`/restart`、`/status` 等指令

## 2. 頻道/平台支援

| 平台 | 支援狀態 |
|------|----------|
| Telegram | ✅ |
| Discord | ✅ |
| WeChat (微信) | ✅ |
| Feishu (飛書) | ✅ |
| Slack | ✅ |
| Email | ✅ |
| QQ | ✅ |
| DingTalk (釘釘) | ✅ |
| WhatsApp | ✅ |
| Matrix | ✅ |
| WebSocket | ✅ |
| Line | ❌ 未提及 |
| Signal | ❌ 未提及 |
| Teams | ❌ 未提及 |

## 3. 部署方式

### 安裝方式（三種）
1. **從原始碼安裝**: `git clone` + `pip install -e .`
2. **uv 工具安裝**: `uv tool install nanobot-ai`
3. **PyPI**: `pip install nanobot-ai`

### 初始設定
1. 執行 `nanobot onboard`（互動式設定精靈，含模型自動完成）
2. 配置 `~/.nanobot/config.json`（API 金鑰、模型選擇）
3. CLI 模式: `nanobot agent` / 伺服器模式: `nanobot gateway`

### 部署路徑
- **Docker** — 提供 docker-compose 配置
- **Linux** — systemd service
- **macOS** — LaunchAgent
- **Windows** — 支援（具體方式未詳述）

### 依賴項
- Python >= 3.11
- 各平台 API token（Telegram bot token, Discord bot token 等）
- LLM API key（至少一個提供者）

## 4. 特殊/獨有能力

- **研究友好架構** — 刻意保持小而可讀的核心程式碼，適合學術研究和修改（HKUDS 是香港大學數據科學實驗室）
- **Dream 記憶 + 技能發現** — 兩階段記憶系統，自動發現和學習技能，這是相對獨特的設計
- **自然語言 cron 排程** — 用自然語言描述排程，而非 cron 語法
- **串流推理展示** — 在回答前展示推理過程
- **極廣泛的中國平台支援** — 微信、飛書、QQ、釘釘等中國通訊平台原生支援，這在西方開源 agent 中非常少見
- **OpenAI 相容 API 模式** — `nanobot gateway` 可讓其作為 OpenAI API 相容伺服器
- **Langfuse 整合** — 內建可觀測性
- **Jinja2 模板** — 可自訂回應格式
- **原子性 session 寫入 + 自動修復** — 穩健的 session 持久化

## 5. 活躍度數據

| 指標 | 數值 |
|------|------|
| Stars | 42,546 |
| Forks | 7,474 |
| Commits (main) | ~2,477 |
| Contributors | 30+ |
| Releases | 頻繁（最近 5 個 release 在 2026-03-27 ~ 2026-04-29，約每 1-2 週一次） |
| 最新 Release | v0.1.5.post3 (2026-04-29) |
| 建立至今 | ~3.5 個月 (2026-02-01 建立) |
| Issues 總數 | 281 |

**活躍度評估**: 極度活躍。3.5 個月內達到 42K+ stars、2477 commits、30+ contributors，release 頻率約每 1-2 週。這是一個高速成長的專案。

## 6. 技術架構

### 語言組成
| 語言 | 大小 (bytes) | 佔比估算 |
|------|-------------|----------|
| Python | 3,848,582 | ~88% |
| TypeScript | 470,021 | ~11% |
| Shell | 9,375 | <1% |
| HTML | 6,005 | <1% |
| CSS | 5,848 | <1% |
| JavaScript | 4,645 | <1% |
| Dockerfile | 1,811 | <1% |

### 架構模組
- **Agent Runner** — 核心代理迴圈，含生命週期 hooks
- **Channel Plugins** — 各平台整合（Telegram, Discord, WeChat 等），含命令路由
- **Provider 抽象層** — LLM 提供者抽象（OpenAI, Anthropic, DeepSeek 等）
- **記憶系統** — Token-based 壓縮 + Dream 兩階段記憶 + Line-age 追蹤
- **工具執行框架** — MCP 支援、工具模板
- **Gateway** — OpenAI 相容 API 伺服器模式

### 文件結構
- `docs/` — 開發版文件（configuration, chat-apps, deployment, openai-api, python-sdk）
- `nanobot.wiki` — 穩定版文件
- `CONTRIBUTING.md` — 含分支策略（main/nightly）

### Topics 標籤
ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, codex, llm, nanobot, openai, openclaw

## 原始引用

> "an open-source and ultra-lightweight AI agent in the spirit of OpenClaw, Claude Code, and Codex"

> "a small and readable core"

> "a small agent loop: messages come in from chat apps, the LLM decides when tools are needed, and memory or skills are pulled in only as context"

> "Token-based memory" with "two-stage Dream memory system"

> "Context compaction that shrinks sessions on the fly"

> "Research-ready codebase designed for study and modification"

> "Streaming reasoning before answers"

> "Natural language cron scheduling"
