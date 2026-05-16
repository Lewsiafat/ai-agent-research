# AI Agent 全方位比較報告 v2

> 研究方法：4 位 Opus 研究員各自獨立研究一個專案，再由 Synthesizer 整合
> 報告日期：2026-05-16
> 研究對象：OpenAB、NanoBot、NanoClaw、Hermes Agent

---

## 摘要（Executive Summary）

這四個開源 AI Agent 各自佔據不同生態位。**Hermes Agent** 是功能最完整、社群最大的全能型 agent，主打自我學習與技能自動生成；**NanoBot** 以極輕量核心與廣泛中國平台支援見長，適合學術研究與亞洲用戶；**NanoClaw** 強調安全隔離與極簡架構，用 container 取代應用層權限控制；**OpenAB** 則專注於 ACP 協議橋接，將任何 coding CLI 接入聊天平台。四者皆為 MIT 授權、活躍開發中，但目標受眾與設計哲學截然不同。

---

## 1. 功能比較（Function Comparison）

| 功能項目 | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|---------|--------|---------|----------|--------------|
| 💬 對話能力 | ✅ Thread-based | ✅ 多輪對話 | ✅ Trigger-based | ✅ 多輪對話 |
| 🔄 多輪對話 | ✅ 自動 thread 延續 | ✅ Session 歷史 | ✅ Per-session 持續 | ✅ Cross-session recall |
| 🧠 記憶系統 | ❌ 無獨立記憶系統 | ✅ Dream 兩階段記憶 | ✅ Per-agent CLAUDE.md | ✅ Agent-curated memory + FTS5 |
| ⏰ 排程任務 | ✅ Config-driven cron | ✅ 自然語言 cron | ✅ 定時/循環任務 | ✅ 自然語言 cron + no_agent mode |
| 🤝 多 Agent 協作 | ✅ Bot-to-bot messaging | ⚠️ 未明確提及 | ⚠️ 多 agent group 但非協作 | ✅ Multi-agent Kanban + subagent |
| 🔧 工具呼叫 | ⚠️ 透過 CLI agent 間接支援 | ✅ MCP 支援 | ✅ MCP tools | ✅ 70+ 內建工具 + MCP |
| 📚 RAG/知識庫 | ❌ 未提及 | ⚠️ 記憶系統可間接實現 | ⚠️ 檔案系統作為知識庫 | ✅ FTS5 搜尋 + context files |
| 🎤 語音支援 | ✅ STT（Groq/OpenAI/Whisper） | ✅ 多模態語音 | ❌ 未提及 | ✅ STT + TTS（Edge/ElevenLabs/OpenAI） |
| 📎 檔案處理 | ✅ 圖片與檔案傳送 | ✅ 多模態 | ✅ Container 內檔案操作 | ✅ 多模態 + 影片分析 |
| 💻 程式碼執行 | ✅ 透過 coding CLI | ⚠️ 未明確提及沙盒 | ✅ Container 內 bash | ✅ 7 種 terminal backend |
| 🌐 網頁搜尋 | ❌ 未提及 | ✅ 內建搜尋 | ✅ 搜尋+抓取 | ✅ 多 provider（Exa/Firecrawl） |
| 🤖 LLM 提供者數量 | 7+ CLI 後端 | 15+ | 多個（Claude 原生 + OpenRouter/Ollama/Codex） | 200+（含 OpenRouter） |
| 📈 自學能力 | ❌ | ✅ 技能發現學習 | ❌ | ✅ 自動技能生成+自我改進 |
| 👤 使用者建模 | ❌ | ❌ 未提及 | ❌ | ✅ Honcho 使用者建模 |
| 🖥️ 瀏覽器操作 | ❌ | ❌ 未提及 | ❌ 未提及 | ✅ CamoFox + Computer Use |
| 🎨 圖片/影片生成 | ❌ | ❌ 未提及 | ❌ | ✅ fal 圖片 + 影片生成 |
| 🔐 憑證安全管理 | ⚠️ K8s secrets | ⚠️ 標準 env | ✅ OneCLI Agent Vault | ✅ Secret redaction + path security |
| 📊 可觀測性 | ❌ | ✅ Langfuse 整合 | ❌ | ⚠️ Trajectory export |
| 🌍 國際化 | ❌ | ❌ 未提及 | ❌ | ✅ 7 種語言 |
| 🔌 OpenAI 相容 API | ❌ | ✅ Gateway 模式 | ❌ | ❌ 未提及 |
| 📡 即時串流 | ✅ Edit-streaming 1.5s | ✅ Streaming reasoning | ❌ 未提及 | ⚠️ 未明確提及 |

### 各 Agent 亮點補充

**OpenAB** — 唯一原生支援 ACP（Agent Client Protocol）的橋接器，可自由切換 7+ 種 coding CLI（Kiro、Claude Code、Codex、Gemini 等）。Edit-streaming 讓 Discord 訊息像 ChatGPT 般即時更新。Rust 編寫，效能優異。

**NanoBot** — 來自香港大學數據科學實驗室（HKUDS），刻意保持小而可讀的核心程式碼，適合學術研究。Dream 兩階段記憶系統（token 壓縮 + 技能發現）是其獨特設計。中國通訊平台支援（微信、飛書、QQ、釘釘）在西方開源 agent 中極為罕見。

**NanoClaw** — 以 Linux container 實現真正 OS 級隔離，不同於應用層權限控制。「Fork-first」自訂哲學鼓勵直接修改程式碼而非配置。Skills over features 的設計讓主幹保持精簡，功能透過 skill 按需安裝。

**Hermes Agent** — 功能最全面的 agent，70+ 工具、200+ 模型、20+ 平台。核心差異化在於自動技能生成與自我改進能力。Multi-agent Kanban board 接近生產級多 agent 編排。由 Nous Research 開發，社群規模遠超其他三者。

---

## 2. 頻道支援（Channel Support）

### 即時通訊

| 平台 | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|------|--------|---------|----------|--------------|
| Telegram | ✅ Gateway | ✅ | ✅ | ✅ |
| WhatsApp | ❌ | ✅ | ✅ | ✅ |
| Signal | ❌ | ❌ | ⚠️ RFS | ✅ |
| iMessage | ❌ | ❌ | ✅ | ❌ 未提及 |
| LINE | ✅ Gateway | ❌ | ❌ | ✅ 插件 |
| WeChat（微信） | ❌ | ✅ | ✅ | ❌ 未提及 |
| QQ | ❌ | ✅ | ❌ | ❌ |
| DingTalk（釘釘） | ❌ | ✅ | ❌ | ❌ |
| Feishu（飛書） | ✅ Gateway | ✅ | ❌ | ✅ 工具形式 |
| WeCom（企業微信） | ✅ Gateway | ❌ | ❌ | ❌ |
| SimpleX | ❌ | ❌ | ❌ | ✅ 插件 |

### 團隊協作

| 平台 | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|------|--------|---------|----------|--------------|
| Discord | ✅ 原生 | ✅ | ✅ | ✅ |
| Slack | ✅ 原生 | ✅ | ✅ | ✅ |
| Microsoft Teams | ⚠️ 提及可擴展 | ❌ | ✅ | ✅ 插件 |
| Google Chat | ✅ Gateway | ❌ | ✅ | ✅ v0.13.0 新增 |
| Matrix | ❌ | ✅ | ✅ | ⚠️ 文件提及 |
| Webex | ❌ | ❌ | ✅ | ❌ |
| Linear | ❌ | ❌ | ✅ | ❌ |

### 其他

| 平台 | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|------|--------|---------|----------|--------------|
| Email | ❌ | ✅ | ✅ Resend | ❌ 未提及 |
| GitHub | ❌ | ❌ | ✅ | ❌ |
| IRC | ❌ | ❌ | ❌ | ✅ 插件 |
| CLI / TUI | ❌ | ✅ | ✅ | ✅ |
| WebSocket | ❌ | ✅ | ❌ | ❌ |
| Web Dashboard | ❌ | ❌ | ❌ | ✅ |

### 頻道總數比較

| Agent | 確認支援平台數 | 連接方式 |
|-------|--------------|---------|
| OpenAB | 7（2 原生 + 5 Gateway） | 原生 + Custom Gateway webhook |
| NanoBot | 11+ | 內建 channel plugin |
| NanoClaw | 13+ | Skills 按需安裝 |
| Hermes Agent | 15-20+ | 核心 + 插件 + pluggable surfaces |

---

## 3. 部署難度（Deploy Difficulty）

| 評估項目 | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|---------|--------|---------|----------|--------------|
| 安裝複雜度（1-5） | ⭐⭐⭐⭐⭐ 5 | ⭐⭐ 2 | ⭐⭐⭐ 3 | ⭐⭐ 2 |
| Linux 支援 | ✅ Docker/K8s | ✅ 原生 | ✅ 原生 | ✅ 原生 |
| macOS 支援 | ⚠️ 僅透過 Docker | ✅ LaunchAgent | ✅ Docker/Apple Container | ✅ 原生 |
| Windows 支援 | ⚠️ 僅透過 Docker | ⚠️ 未詳述 | ⚠️ WSL2 | ⚠️ Early Beta / WSL2 |
| 主要依賴項 | Kubernetes, Docker, Rust binary | Python 3.11+, pip/uv | Node.js 20+, pnpm, Docker | Python 3.11+, Git |
| 非開發者設定時間 | 🕐 2-4 小時 | 🕐 15-30 分鐘 | 🕐 30-60 分鐘 | 🕐 15-30 分鐘 |
| 自架選項 | ✅ K8s / Docker | ✅ VPS / Docker | ✅ VPS / Docker | ✅ VPS / Docker / Serverless |
| 雲端/託管選項 | ❌ 僅自架 | ❌ 僅自架 | ❌ 僅自架 | ⚠️ Modal/Daytona serverless |
| 一鍵安裝 | ❌ 需 Helm/kubectl | ✅ `nanobot onboard` | ✅ `bash nanoclaw.sh` | ✅ curl 一鍵腳本 |
| 設定方式 | TOML 設定檔 | JSON 設定 + 互動精靈 | 直接改程式碼（fork-first） | 互動式 CLI（`hermes setup`） |
| 錯誤恢復 | ❌ 手動除錯 | ❌ 手動除錯 | ✅ 自動呼叫 Claude Code 診斷 | ✅ `hermes doctor` 診斷 |

### 部署難度總評

- **最易上手**：NanoBot 和 Hermes Agent 並列 — 都有 pip 安裝 + 互動式設定精靈
- **中等難度**：NanoClaw — 一鍵腳本但需要 Docker 環境，fork-first 哲學對非開發者不友善
- **最高門檻**：OpenAB — 需要 Kubernetes 叢集，面向 DevOps/SRE 專業人員

---

## 4. 特殊/獨有能力（Special Abilities）

### 🔶 OpenAB — ACP 協議先驅

| 獨有能力 | 說明 |
|---------|------|
| ACP 原生支援 | 目前少數直接支援 Agent Client Protocol 的專案 |
| 可插拔 Agent 後端 | 一個配置切換 7+ 種 coding CLI（Kiro、Claude Code、Codex、Gemini 等） |
| Agent 控制回覆 | `[[reply_to:id]]` directive 讓 agent 選擇回覆特定訊息 |
| Edit-streaming | 1.5 秒間隔即時更新 Discord/Slack 訊息，類似 ChatGPT 串流效果 |
| Bot-to-bot 協作 | 多個 coding agent 在同一頻道協調工作 |

### 🟢 NanoBot — 學術研究型輕量 Agent

| 獨有能力 | 說明 |
|---------|------|
| Dream 兩階段記憶 | Token 壓縮 + 技能發現學習的獨特記憶架構 |
| 中國平台全覆蓋 | 微信、飛書、QQ、釘釘原生支援，西方 agent 中極罕見 |
| OpenAI 相容 API | `nanobot gateway` 讓其作為 OpenAI API 相容伺服器 |
| 研究友好架構 | 刻意保持小核心，來自香港大學實驗室，適合學術修改 |
| Langfuse 可觀測性 | 內建 AI 操作監控整合 |

### 🔵 NanoClaw — 安全隔離派

| 獨有能力 | 說明 |
|---------|------|
| OS 級 Container 隔離 | Linux container 檔案系統隔離，非應用層權限檢查 |
| OneCLI Agent Vault | API key 不進 container，proxy 層即時注入，支援 per-agent 政策 |
| Fork-first 哲學 | 鼓勵 fork 後用 Claude Code 直接修改，「Don't add features, add skills」 |
| AI-native 安裝 | 確定性腳本 + 遇錯自動呼叫 Claude Code 診斷 |
| 雙 SQLite 架構 | inbound.db / outbound.db 單一寫入者設計，無跨掛載競爭 |
| Apple Container 支援 | macOS 原生 container 選項 |

### 🟣 Hermes Agent — 自我進化型全能 Agent

| 獨有能力 | 說明 |
|---------|------|
| 自動技能生成+自我改進 | 完成任務後自動建立可重用技能，使用中持續改進 |
| Skills Hub (agentskills.io) | 開放技能市集，社群共享技能 |
| 7 種 Terminal Backend | Local/Docker/SSH/Singularity/Modal/Daytona/Vercel — 遠超同類 |
| Multi-Agent Kanban | 含 heartbeat、zombie detection、retry — 生產級多 agent 編排 |
| 200+ 模型支援 | 透過 OpenRouter 等涵蓋幾乎所有主流 LLM |
| Persistent Goals | `/goal` 跨對話保持目標專注 |
| OpenClaw 遷移工具 | 自動匯入 persona、記憶、技能、API keys |
| Computer Use + 瀏覽器 | CamoFox 瀏覽器、Computer Use 工具 |
| 供應鏈安全防護 | 精確 pin 依賴版本，回應 "Mini Shai-Hulud" 攻擊事件 |

---

## 5. 活躍度（GitHub Activity）

| 指標 | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|------|--------|---------|----------|--------------|
| ⭐ Stars | 467 | 42,546 | 28,897 | 152,148 |
| 🍴 Forks | 119 | 7,474 | 12,812 | 24,183 |
| 👁️ Watchers | 3 | 202 | 122 | 587 |
| ❗ Open Issues | 71 | 281 | 220 | ~11,542 |
| 📝 Commits | 未記載 | ~2,477 | 未記載（v2.0.63+） | ~8,454 |
| 👥 Contributors | 36+ | 30+ | 30+ | ~1,124 |
| 📦 最新 Release | v0.8.3-beta.9 (2026-05-13) | v0.1.5.post3 (2026-04-29) | v2.0.63 (2026-05-15) | v0.13.0 (2026-05-07) |
| 📅 建立日期 | 2026-04-03 | 2026-02-01 | 2026-01-31 | 2025-07-22 |
| 🕐 專案年齡 | ~6 週 | ~3.5 個月 | ~3.5 個月 | ~10 個月 |
| 🔄 Release 頻率 | 每 1-2 天（beta） | 每 1-2 週 | 頻繁迭代 | 每週 |
| 📐 主要語言 | Rust | Python | TypeScript | Python |
| 📜 授權 | MIT | MIT | MIT | MIT |

### 活躍度趨勢分析

**Hermes Agent** 以 152K stars 和 1,124 contributors 遠遠領先，是目前成長最快的 AI agent 開源專案之一。10 個月內達到這個規模，且維持每週 release 的節奏，顯示強勁的社群動能和開發團隊投入。

**NanoBot** 在 3.5 個月內累積 42K+ stars，成長速度驚人，顯示「輕量 agent」概念有巨大市場需求。來自學術機構（HKUDS）的背景為其帶來獨特的研究社群。

**NanoClaw** 同樣在 3.5 個月內達到近 29K stars，12.8K forks 的數字顯示大量用戶在 fork 後自訂（符合其 fork-first 哲學）。forks/stars 比率（44%）遠高於其他專案，佐證其設計理念被社群接受。

**OpenAB** 最年輕（僅 6 週），467 stars 相對較少，但 100+ releases 的頻率極為驚人（每 1-2 天一個 beta），且 36 contributors 對於如此年輕的專案來說表現突出。以 Rust 編寫也限制了潛在貢獻者的範圍。

---

## 6. 綜合推薦矩陣（Final Recommendation Matrix）

| 使用場景 | 🥇 最佳選擇 | 🥈 替代 | 理由 |
|---------|------------|--------|------|
| 個人全能助手（多平台） | Hermes Agent | NanoClaw | 功能最全面、平台最多、自學能力讓其越用越好 |
| Discord/Slack coding 助手 | OpenAB | Hermes Agent | 原生串流、多 CLI 切換、ACP 協議專為此設計 |
| WhatsApp 個人助手 | NanoClaw | Hermes Agent | WhatsApp 原生支援 + container 安全隔離 |
| 中國通訊平台整合 | NanoBot | Hermes Agent | 微信/飛書/QQ/釘釘全覆蓋，其他 agent 極少支援 |
| 學術研究/修改 | NanoBot | NanoClaw | 刻意保持小核心、可讀性高、來自學術機構 |
| 企業級安全部署 | NanoClaw | Hermes Agent | OS 級 container 隔離 + Agent Vault 憑證管理 |
| 多 Agent 協作工作流 | Hermes Agent | OpenAB | Multi-agent Kanban + subagent 遠超同類 |
| 極簡/無依賴部署 | NanoBot | NanoClaw | `pip install` 即可，最少依賴 |
| Kubernetes 雲原生 | OpenAB | Hermes Agent | 唯一內建 Helm chart + K8s manifests |
| 非開發者自架 | Hermes Agent | NanoBot | 一鍵安裝 + `hermes doctor` + 互動式設定 |
| 語音互動（STT+TTS） | Hermes Agent | OpenAB | TTS 多 provider + 語音克隆，最完整語音體驗 |
| 自動化/排程任務 | Hermes Agent | NanoBot | 自然語言 cron + no_agent mode + Persistent Goals |
| 輕量 VPS 部署 | NanoBot | NanoClaw | 資源佔用最少，Python 單 process |
| 多模型切換/比較 | Hermes Agent | NanoBot | 200+ 模型支援，`hermes model` 即時切換 |

---

## 一句話總結

| Agent | 核心定位 |
|-------|---------|
| 🔶 **OpenAB** | 將任何 coding CLI 橋接到 Discord/Slack 的雲原生 ACP 協議中間層 |
| 🟢 **NanoBot** | 小而可讀的學術級輕量 agent，廣泛覆蓋中國通訊平台 |
| 🔵 **NanoClaw** | 以 container 隔離為核心的安全至上 agent，鼓勵 fork 自訂 |
| 🟣 **Hermes Agent** | 會自我學習與進化的全能型 agent，功能、平台、模型支援均為四者之冠 |
