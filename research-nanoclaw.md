# NanoClaw 研究報告

## 基本資訊

| 項目 | 數值 |
|------|------|
| Stars | 28,897 |
| Forks | 12,812 |
| Watchers | 122 |
| Open Issues | 220 |
| 建立日期 | 2026-01-31 |
| 最後 Push | 2026-05-15 |
| 主要語言 | TypeScript |
| 授權 | MIT License |
| 可見度 | Public |
| 描述 | A lightweight alternative to OpenClaw that runs in containers for security. Connects to WhatsApp, Telegram, Slack, Discord, Gmail and other messaging apps, has memory, scheduled jobs, and runs directly on Anthropic's Agents SDK |

---

## 1. 核心功能（詳細列出所有功能）

- **多頻道訊息整合** — 連接多種通訊平台，透過 trigger word（預設 `@Andy`）與 AI 助手互動
- **Container 隔離執行** — 每個 agent 在獨立的 Linux container 中執行，檔案系統隔離，bash 指令在 container 內執行而非主機
- **Per-agent 工作區** — 每個 agent group 擁有獨立的 `CLAUDE.md`、記憶體、container 和掛載目錄
- **排程任務** — 支援定時/循環任務，可由 Claude 執行並回傳訊息
- **網頁存取** — 搜尋和抓取網頁內容
- **彈性隔離模型** — 三種模式：每個頻道獨立 agent、多頻道共享一個 agent、多頻道共享同一對話 session
- **憑證安全** — Agent 不直接持有 API key，透過 OneCLI Agent Vault 在請求時注入憑證，支援 per-agent 政策和速率限制
- **Skills 系統** — 透過 `/add-<name>` 技能安裝新頻道或 provider，不會在主幹增加不需要的功能
- **自訂化** — 無設定檔，直接用 Claude Code 修改程式碼來自訂行為（改 trigger word、自訂回應風格等）
- **自動診斷** — 安裝/設定失敗時自動呼叫 Claude Code 診斷並恢復
- **v1 遷移工具** — 提供 `migrate-v2.sh` 從 v1 平滑遷移

---

## 2. 頻道/平台支援

透過 `/add-<channel>` skills 按需安裝：

| 平台 | 狀態 | 備註 |
|------|------|------|
| WhatsApp | ✅ | 完整支援 |
| Telegram | ✅ | 完整支援 |
| Discord | ✅ | 完整支援 |
| Slack | ✅ | 完整支援 |
| Microsoft Teams | ✅ | README 中明確列出 |
| iMessage | ✅ | README 中明確列出 |
| Matrix | ✅ | README 中明確列出 |
| Google Chat | ✅ | README 中明確列出 |
| Webex | ✅ | README 中明確列出 |
| Linear | ✅ | README 中明確列出 |
| GitHub | ✅ | README 中明確列出 |
| WeChat | ✅ | README 中明確列出 |
| Email (Resend) | ✅ | 透過 Resend 服務 |
| Signal | ⚠️ | 列為 RFS（Request for Skills），尚未實作 |
| Local CLI | ✅ | 安裝時可選擇 |

---

## 3. 部署方式

### 安裝步驟
```bash
git clone https://github.com/nanocoai/nanoclaw.git nanoclaw-v2
cd nanoclaw-v2
bash nanoclaw.sh
```

`nanoclaw.sh` 會自動：
1. 安裝 Node.js 20+、pnpm 10+ 和 Docker（如缺少）
2. 透過 OneCLI 註冊 Anthropic 憑證
3. 建構 agent container
4. 配對第一個頻道（Telegram / Discord / WhatsApp / CLI）
5. 失敗時自動呼叫 Claude Code 診斷

### 系統需求
- macOS 或 Linux（Windows 透過 WSL2）
- Node.js 20+ 和 pnpm 10+
- Docker Desktop（macOS/Windows）或 Docker Engine（Linux）
- Claude Code（用於自訂、除錯、錯誤恢復）

### Container 執行環境選項
- **Docker**（預設，跨平台）
- **Apple Container**（macOS 原生選項，透過 `/convert-to-apple-container`）
- **Docker Sandboxes**（micro-VM 額外隔離層）

---

## 4. 特殊/獨有能力

1. **真正的 OS 級隔離** — 不同於 OpenClaw 的應用層權限檢查，NanoClaw 使用 Linux container 做檔案系統隔離
2. **極小程式碼量** — 刻意保持精簡，作者強調「小到可以理解」，對比 OpenClaw 的近 50 萬行程式碼
3. **Fork-first 自訂哲學** — 鼓勵使用者 fork 後用 Claude Code 直接修改程式碼，而非透過設定檔
4. **OneCLI Agent Vault 憑證管理** — API key 不進入 container，在 proxy 層注入，支援 per-agent 政策
5. **AI-native 混合設計** — 安裝流程是確定性腳本，遇到需要判斷的步驟才交給 Claude Code
6. **雙 SQLite 架構** — 每個 session 有 `inbound.db` 和 `outbound.db`，單一寫入者，無跨掛載競爭
7. **多 Provider 支援** — 除 Claude 外，可用 `/add-opencode`（OpenRouter、Google、DeepSeek）、`/add-ollama-provider`（本地模型）、`/add-codex`（OpenAI Codex）
8. **Skills over features** — 主幹只含 registry 和基礎設施，頻道和 provider 透過 branch + skill 安裝

---

## 5. 活躍度數據

| 指標 | 數值 |
|------|------|
| Stars | 28,897（4 個月內） |
| Forks | 12,812 |
| Contributors | 30+（API 回傳的分頁上限） |
| Open Issues | 220 |
| 已知 Tags | v1.1.6, v1.2.0, v2.0.54, v2.0.63 |
| 最新 Release | v2.0.63（2026-05-15） |
| GitHub Release 數量 | 1（僅 v2.0.63 標為正式 release） |
| 建立至今 | 約 3.5 個月（2026-01-31 ~ 2026-05-16） |
| 最後更新 | 2026-05-16（昨天） |

**活躍度評估：** 極度活躍。3.5 個月內獲得近 29K stars 和 12.8K forks，版本號快速迭代（v2.0.63 表示至少 63 次小版本更新），幾乎每天都有 push。

---

## 6. 技術架構

### 語言分布
| 語言 | 大小（bytes） | 用途 |
|------|-------------|------|
| TypeScript | 1,499,574 | 主要程式碼 |
| Shell | 139,819 | 安裝腳本、遷移工具 |
| Python | 13,555 | 輔助工具 |
| Dockerfile | 5,522 | Container 定義 |
| Swift | 5,262 | 可能為 Apple Container 支援 |
| JavaScript | 984 | 少量輔助 |

### 架構流程
```
messaging apps → host process (router) → inbound.db → container (Bun, Claude Agent SDK) → outbound.db → host process (delivery) → messaging apps
```

### 關鍵檔案
- `src/index.ts` — 入口：DB 初始化、頻道 adapter、delivery 輪詢
- `src/router.ts` — 入站路由：messaging group → agent group → session → inbound.db
- `src/delivery.ts` — 輪詢 outbound.db，透過 adapter 發送
- `src/host-sweep.ts` — 60 秒掃描：過期偵測、排程喚醒、循環任務
- `src/session-manager.ts` — Session 解析、開啟 inbound/outbound DB
- `src/container-runner.ts` — 產生 per-agent-group container、OneCLI 憑證注入
- `src/db/` — 中央 DB（users、roles、agent groups、messaging groups）
- `src/channels/` — 頻道 adapter 基礎設施
- `src/providers/` — Provider 設定（claude 內建，其他透過 skill）
- `container/agent-runner/` — Bun agent-runner：輪詢迴圈、MCP tools、provider 抽象
- `groups/<folder>/` — Per-agent-group 檔案系統

### 框架/依賴
- **Runtime:** Node.js（host）、Bun（container 內 agent-runner）
- **AI SDK:** Anthropic Claude Agent SDK（原生）
- **Container:** Docker / Apple Container
- **憑證管理:** OneCLI Agent Vault
- **DB:** SQLite（inbound.db / outbound.db per session，central DB）
- **Package Manager:** pnpm

### Repository Topics
`ai-agents`, `ai-assistant`, `claude-code`, `claude-skills`, `openclaw`

---

## 原始引用

> "OpenClaw is an impressive project, but I wouldn't have been able to sleep if I had given complex software I didn't understand full access to my life. OpenClaw has nearly half a million lines of code, 53 config files, and 70+ dependencies."

> "NanoClaw provides that same core functionality, but in a codebase small enough to understand: one process and a handful of files. Claude agents run in their own Linux containers with filesystem isolation, not merely behind permission checks."

> "Small enough to understand. One process, a few source files and no microservices."

> "Secure by isolation. Agents run in Linux containers and they can only see what's explicitly mounted."

> "NanoClaw isn't a monolithic framework; it's software that fits each user's exact needs. Instead of becoming bloatware, NanoClaw is designed to be bespoke."

> "Don't add features. Add skills."

> "Skills we'd like to see: /add-signal — Add Signal as a channel"

> "Only security fixes, bug fixes, and clear improvements will be accepted to the base configuration. That's all."
