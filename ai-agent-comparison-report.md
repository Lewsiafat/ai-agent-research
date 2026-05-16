# AI Agent 全方位比較報告

> 報告日期：2026-05-16
> 研究對象：OpenAB、NanoBot、NanoClaw、Hermes Agent
> 資料來源：各專案 GitHub 倉庫（README、API 數據、文件結構）

---

## 報告摘要（Executive Summary）

2026 年上半年，開源 AI Agent 生態系統呈現爆發性成長。本報告比較四個定位各異的專案：**Hermes Agent** 是目前星數最高（152K）的全能型個人 AI 代理，主打「會自我成長的 Agent」；**NanoBot** 以超輕量 Python 框架吸引 42K 星，專注研究友善與易讀性；**NanoClaw** 以容器安全隔離為核心賣點，TypeScript 生態獲 29K 星；**OpenAB** 則是 Rust 打造的雲原生 ACP 橋接器，專攻將 Discord/Slack 連接到編程 CLI 工具。四者在架構哲學、目標用戶、頻道支援上各有側重，開發者應根據使用場景選擇。

---

## 1. 功能比較（Function Comparison）

### 功能對照表

| 功能 Feature | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|:---|:---:|:---:|:---:|:---:|
| 對話能力 Conversation | ✅ | ✅ | ✅ | ✅ |
| 多輪對話 Multi-turn | ✅ Thread-based | ✅ | ✅ | ✅ |
| 記憶系統 Memory | ❌ | ✅ Dream 二階段記憶 | ✅ 檔案式記憶 | ✅ 持久記憶+定期強化 |
| 排程任務 Scheduled Tasks | ✅ Cron jobs | ✅ Cron | ✅ Cron | ✅ 自然語言排程 |
| 多 Agent 協作 Multi-Agent | ✅ Bot-to-bot | ⚠️ 有限 | ✅ Agent Teams | ✅ Subagent 平行派送 |
| 工具呼叫 Tool Use | ✅ via ACP CLI | ✅ MCP 整合 | ✅ MCP + Skills | ✅ MCP + Skills |
| RAG/知識庫 Knowledge Base | ❌ | ⚠️ 基本 | ⚠️ 檔案搜尋 | ✅ 全文搜尋+摘要 |
| 語音支援 Voice | ✅ 語音轉文字 | ✅ 多頻道語音 | ⚠️ 未明確 | ✅ 語音備忘錄轉錄 |
| 檔案處理 File Handling | ✅ 圖片/檔案 | ✅ 圖片/影片/文件 | ✅ 讀寫檔案系統 | ✅ 完整檔案系統 |
| 程式碼執行 Code Execution | ✅ 透過 CLI Agent | ⚠️ 有限沙盒 | ✅ 容器內 Bash | ✅ 多後端執行 |
| 串流輸出 Streaming | ✅ 即時編輯更新 | ✅ 端對端串流 | ✅ | ✅ |
| 網頁搜尋 Web Search | ❌ | ✅ 多提供者 | ✅ | ✅ |
| LLM 提供者 Providers | N/A（透過 CLI） | ✅ 20+ 提供者 | ✅ Claude/OpenRouter/Ollama | ✅ 200+ 提供者 |
| 自學能力 Self-Improving | ❌ | ❌ | ❌ | ✅ 自動建立 Skills |
| 使用者建模 User Profiling | ❌ | ❌ | ❌ | ✅ Honcho 框架 |

### 補充說明

- **OpenAB** 定位不同於其他三者：它不是獨立的 AI Agent，而是一個「ACP 橋接器」，負責把聊天平台的訊息轉發給底層的編程 CLI（如 Kiro、Claude Code、Codex 等）。它本身不處理 LLM 推理，而是讓已有的 Agent CLI 透過 Discord/Slack 進行互動。
- **NanoBot** 強調「研究友善」——核心 agent loop 刻意保持簡單易讀，適合想理解 AI Agent 原理或進行二次開發的研究者。
- **NanoClaw** 的容器隔離模型是其最大特色——每個 Agent session 在獨立 Linux 容器中運行，具備真正的檔案系統隔離。
- **Hermes Agent** 的自學迴圈（self-improving loop）是獨一無二的功能：它能從複雜任務中自動建立可重用的 Skills，隨時間成長。

---

## 2. 頻道支援（Channel Support）

| 頻道 Channel | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|:---|:---:|:---:|:---:|:---:|
| Discord | ✅ 原生 | ✅ | ✅ | ✅ |
| Slack | ✅ 原生 | ✅ | ✅ | ✅ |
| Telegram | ✅ Gateway | ✅ | ✅ | ✅ |
| WhatsApp | ❌ | ✅ | ✅ | ✅ |
| Signal | ❌ | ❌ | ❌ | ✅ |
| iMessage | ❌ | ❌ | ✅ | ❌ |
| LINE | ✅ Gateway | ❌ | ❌ | ❌ |
| 飛書/Lark | ✅ Gateway | ✅ | ❌ | ❌ |
| 釘釘 DingTalk | ❌ | ✅ | ❌ | ❌ |
| WeChat/微信 | ❌ | ✅ | ✅ | ❌ |
| 企業微信 WeCom | ✅ Gateway | ✅ | ❌ | ❌ |
| QQ | ❌ | ✅ | ❌ | ❌ |
| Matrix | ❌ | ✅ | ✅ | ❌ |
| Microsoft Teams | ❌ | ✅ | ✅ | ❌ |
| Google Chat | ✅ Gateway | ❌ | ✅ | ❌ |
| Email | ❌ | ✅ | ✅ (Gmail/Resend) | ❌ |
| GitHub | ❌ | ❌ | ✅ | ❌ |
| Linear | ❌ | ❌ | ✅ | ❌ |
| Webex | ❌ | ❌ | ✅ | ❌ |
| CLI 終端 | ❌ | ✅ | ❌ | ✅ Rich TUI |
| WebSocket | ❌ | ✅ | ❌ | ❌ |

### 頻道支援總結

- **NanoBot** 以 14+ 頻道的廣度領先，特別強於中國生態系統（微信、飛書、釘釘、QQ）。
- **NanoClaw** 覆蓋 13+ 頻道，獨佔 iMessage、GitHub、Linear、Webex 支援。
- **Hermes Agent** 頻道數量較少（5 個），但獨占 Signal 支援，並有強大的 CLI TUI。
- **OpenAB** 核心支援 Discord + Slack，其他透過自建 Gateway webhook 擴展，需較多手動配置。

---

## 3. 部署難度（Deploy Difficulty）

### 評分標準：1（最簡單）至 5（最困難）

| 面向 Aspect | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|:---|:---:|:---:|:---:|:---:|
| 安裝複雜度 Install Complexity | 4 | 2 | 3 | 2 |
| Windows 支援 | ⚠️ 2（需 Docker） | ✅ 4（CI 驗證） | ⚠️ 2（需 WSL2） | ⚠️ 3（PowerShell beta） |
| Mac/Linux 支援 | ✅ 5 | ✅ 5 | ✅ 5 | ✅ 5 |
| 自架 vs 雲端 Self-host vs Cloud | 雲原生優先 | 自架為主 | 自架為主 | 兩者皆佳 |
| 依賴項 Dependencies | Rust/Docker/K8s/Helm | Python 3.11+ | Node 20+/pnpm/Docker | Python 3.11+/uv/ffmpeg |
| 非開發者預估設定時間 | 2-4 小時 | 15-30 分鐘 | 30-60 分鐘 | 10-20 分鐘 |

### 詳細說明

**OpenAB（難度：高）**
- 主要部署路徑是 Kubernetes + Helm，對非 K8s 用戶門檻極高
- 需要設定 Discord Bot Token、啟用 Intent、配置 TOML 檔案
- Rust 編譯需較長時間，Docker 映像檔較大
- 適合已有 K8s 叢集的團隊

**NanoBot（難度：低）**
- `pip install nanobot-ai` 或 `uv tool install nanobot-ai` 一行安裝
- `nanobot onboard` 互動式設定精靈引導配置
- 純 Python，無需 Docker（除非選擇容器部署）
- 對 Python 開發者極度友善

**NanoClaw（難度：中）**
- `bash nanoclaw.sh` 一鍵腳本處理大部分依賴
- 但需要 Docker Desktop/Engine 作為硬性依賴
- 需要設定頻道憑證（WhatsApp 需掃 QR code 等）
- Node.js + pnpm + Docker 三重依賴

**Hermes Agent（難度：低）**
- `curl ... | bash` 一行安裝腳本
- 自動處理 Python、uv、ffmpeg 等依賴
- 多種部署後端（local、Docker、SSH、Modal serverless）
- Modal/Daytona 無伺服器選項適合不想管 VPS 的用戶

---

## 4. 特殊能力（Special Abilities）

### OpenAB — ACP 協議橋接
- **唯一的 ACP（Agent Client Protocol）實現**：可將任何 ACP 相容的 CLI Agent 連接到聊天平台
- **多 Agent 後端切換**：同時支援 Kiro、Claude Code、Codex、Gemini、OpenCode、Copilot、Cursor 七種編程 Agent
- **Session Pool 管理**：每個 thread 一個 CLI process，支援最多 10 個並行 session
- **Emoji 狀態反應系統**：透過 emoji 即時顯示 Agent 處理進度（👀→🤔→🔥→👍）
- **Rust 高性能**：原生編譯，記憶體安全，適合高併發場景

### NanoBot — 研究友善的超輕量框架
- **Dream 二階段記憶架構**：Token-based 記憶系統，自動壓縮與強化長期記憶
- **研究導向設計**：核心 agent loop 刻意保持簡潔可讀，方便學術研究與二次開發
- **中國平台全覆蓋**：微信、飛書、釘釘、QQ、企業微信——對中國用戶最友善
- **Langfuse 可觀測性整合**：內建 LLM 應用監控
- **20+ LLM 提供者**：從 OpenAI 到 Ollama 本地模型全部支援

### NanoClaw — 容器安全隔離
- **真正的容器隔離**：每個 Agent 在獨立 Linux 容器中運行，檔案系統完全隔離，非僅權限檢查
- **OneCLI Agent Vault**：憑證不進入容器，在請求層注入，支援 per-agent 政策與速率限制
- **iMessage 支援**：四者中唯一原生支援 Apple iMessage
- **GitHub/Linear 整合**：可直接與開發工具互動
- **Claude Agent SDK 原生整合**：直接使用 Anthropic 官方 SDK
- **自訂透過程式碼修改**：不用設定檔，直接改 code——對開發者更透明

### Hermes Agent — 自我成長的 AI
- **自學迴圈（Self-Improving Loop）**：自動從複雜任務中學習並建立可重用 Skills——四者中唯一具此能力
- **使用者建模（User Profiling）**：透過 Honcho 框架建立用戶模型，越用越懂你
- **7 種執行後端**：本地、Docker、SSH、Singularity、Modal、Daytona、Vercel Sandbox
- **200+ LLM 提供者**：透過 OpenRouter 支援最廣泛的模型選擇
- **OpenClaw 遷移工具**：`hermes claw migrate` 可一鍵從 OpenClaw 遷移
- **全文搜尋**：SQLite FTS5 對話歷史搜尋 + LLM 摘要
- **Signal 支援**：四者中唯一支援 Signal 通訊
- **$5 VPS 可跑**：官方明確聲稱可在最低成本硬體上運行

---

## 5. 活躍度（Activity）

### 數據總覽（截至 2026-05-16）

| 指標 Metric | OpenAB | NanoBot | NanoClaw | Hermes Agent |
|:---|:---:|:---:|:---:|:---:|
| GitHub Stars ⭐ | 467 | 42,546 | 28,897 | 152,142 |
| Forks 🍴 | 119 | 7,474 | 12,812 | 24,183 |
| Watchers 👀 | 3 | 202 | 122 | 586 |
| Open Issues | 71 | 894 | 651 | 11,545 |
| 總 Commits | 688 | 2,477 | 1,629 | 8,453 |
| Contributors | 30+ | 30+ | 30+ | 30+ |
| 最新 Release | v0.8.3-beta.9 (May 13) | v0.1.5.post3 (Apr 2026) | v2.0.63 (May 15) | v0.13.0 (May 7) |
| Release 數量 | 103+ | 15+ | 頻繁 tag | 12+ |
| 建立日期 | 2026-04-03 | 2026-02-01 | 2026-01-31 | 2025-07-22 |
| 最後 Push | May 15, 2026 | May 15, 2026 | May 15, 2026 | May 16, 2026 |
| 授權 License | MIT | MIT | MIT | MIT |

### 活躍度分析

**Hermes Agent** 🏆
- 絕對王者：152K 星、8.4K commits、586 watchers
- 歷史最悠久（2025 年 7 月創建），社群最成熟
- 11K+ open issues 反映龐大用戶基數但也可能代表維護壓力
- 官方文件站 + Discord 社群

**NanoBot** 🥈
- 42.5K 星，成長迅速（2026 年 2 月才創建）
- 2,477 commits 在 3.5 個月內，開發節奏極快
- 分 `main`（穩定）與 `nightly`（實驗）兩個分支策略
- 社群涵蓋 Discord、飛書、微信群

**NanoClaw** 🥉
- 28.9K 星，Fork 數量（12.8K）相對星數比例很高，代表用戶深度參與
- 1,629 commits，穩定持續更新
- v2.0.63 代表頻繁的版本迭代
- 官方文件站 docs.nanoclaw.dev + Discord

**OpenAB**
- 467 星，規模最小但最年輕（2026 年 4 月才創建）
- 688 commits 在 6 週內，開發非常密集
- 103 個 Release 代表極高的發佈頻率
- 專注於 Rust/K8s 生態，目標用戶群較窄

---

## 綜合建議（Final Recommendation）

### 使用場景推薦矩陣

| 使用場景 Use Case | 最佳選擇 Best Pick | 替代選擇 Alternative | 說明 |
|:---|:---|:---|:---|
| **非技術用戶個人助理** | Hermes Agent | NanoBot | Hermes 安裝最簡單、自學能力強、無需懂程式 |
| **開發者自架 AI 助理** | NanoClaw | NanoBot | NanoClaw 容器隔離安全、自訂彈性高 |
| **研究/學習 AI Agent 原理** | NanoBot | — | 核心 loop 刻意保持簡潔可讀，最適合學習 |
| **企業級部署（K8s）** | OpenAB | NanoClaw | OpenAB 雲原生設計、Helm chart 就緒 |
| **WhatsApp 整合** | NanoClaw | NanoBot / Hermes | NanoClaw 的 WhatsApp 支援最成熟穩定 |
| **中國平台整合** | NanoBot | — | 唯一完整支援微信/飛書/釘釘/QQ 的方案 |
| **編程 Agent 團隊協作** | OpenAB | — | 唯一可同時橋接多種 IDE Agent 的方案 |
| **隱私敏感場景** | NanoClaw | Hermes (local backend) | 容器隔離 + Agent Vault 憑證管理 |
| **低成本部署（$5 VPS）** | Hermes Agent | NanoBot | 官方明確支援低配硬體 |
| **多 LLM 提供者支援** | Hermes Agent | NanoBot | 200+ 提供者，模型切換最靈活 |
| **iMessage 用戶** | NanoClaw | — | 唯一支援 iMessage 的方案 |
| **Signal 用戶** | Hermes Agent | — | 唯一支援 Signal 的方案 |

### 總結一句話

- **Hermes Agent**：功能最全、社群最大、適合「我要最強的那個」的用戶
- **NanoBot**：輕量好上手、中國生態友善、適合想研究或快速部署的開發者
- **NanoClaw**：安全隔離第一、訊息平台整合深入、適合重視安全的自架用戶
- **OpenAB**：定位獨特的 ACP 橋接器、適合已有 K8s 且想用聊天操控 IDE Agent 的團隊

---

*本報告基於 2026-05-16 從各 GitHub 倉庫公開資料擷取，數據可能隨時變動。*
