# OpenAB 研究報告

## 基本資訊
- **Stars**: 467 / **Forks**: 119 / **Watchers**: 3 / **Open Issues**: 71
- **建立日期**: 2026-04-03 / **最後 Push**: 2026-05-15
- **主要語言**: Rust（951KB Rust, 3KB Go Template, 2.5KB Dockerfile）
- **授權**: MIT License
- **描述**: A lightweight, secure, cloud-native ACP harness that bridges Discord and any ACP-compatible coding CLI.
- **Repo 大小**: ~14.6 MB
- **Contributors**: 36+
- **Releases**: 100+ (最新: openab-0.8.3-beta.9, 2026-05-13)

---

## 1. 核心功能

- **ACP（Agent Client Protocol）橋接**: 透過 stdio JSON-RPC 連接 Discord/Slack 與任何 ACP 相容的 coding CLI
- **多平台聊天支援**: Discord（原生）、Slack（原生 Socket Mode）、Telegram/LINE/Feishu/Google Chat/WeCom（透過 Custom Gateway）
- **可插拔 Agent 後端**: 支援切換不同 CLI agent — Kiro CLI（預設）、Claude Code、Codex、Gemini、OpenCode、Copilot CLI、Cursor
- **@mention 觸發**: 在允許的頻道 @mention bot 即可開始對話
- **Thread-based 多輪對話**: 自動建立 thread，後續不需要 @mention
- **多 Agent 協作**: bot-to-bot messaging，支援協調式工作流
- **Agent 控制回覆目標**: agent 可透過 `[[reply_to:id]]` directive 選擇回覆哪條訊息
- **Edit-streaming**: 每 1.5 秒即時更新 Discord 訊息（streaming tokens）
- **Emoji 狀態反應**: 顯示處理狀態（👀→🤔→🔥/👨‍💻/⚡→👍+隨機表情）
- **圖片與檔案支援**: 透過聊天傳送圖片和檔案
- **排程訊息**: config-driven cron jobs，自動化 agent 提示
- **Slash commands**: 內建 slash command 支援
- **Session Pool**: 每個 thread 一個 CLI process，自動管理生命週期
- **語音訊息 STT**: 自動轉錄 Discord 語音訊息（支援 Groq、OpenAI、或 local Whisper server）
- **Kubernetes-ready**: 附帶 Dockerfile + k8s manifests + Helm chart，PVC 持久化認證

---

## 2. 頻道/平台支援

| 平台 | 支援狀態 | 連接方式 | 備註 |
|------|---------|---------|------|
| Discord | ✅ 原生支援 | Gateway WebSocket | 完整功能，thread-based 對話 |
| Slack | ✅ 原生支援 | Socket Mode | 完整功能，與 Discord 同等 |
| Telegram | ✅ 透過 Gateway | Webhook | 需獨立部署 Custom Gateway |
| LINE | ✅ 透過 Gateway | Webhook | 需獨立部署 Custom Gateway |
| Feishu/Lark（飛書） | ✅ 透過 Gateway | WebSocket（預設）/ HTTP webhook | 需獨立部署 Custom Gateway |
| Google Chat | ✅ 透過 Gateway | Webhook | 需獨立部署 Custom Gateway |
| WeCom（企業微信） | ✅ 透過 Gateway | Webhook | 需獨立部署 Custom Gateway |
| MS Teams | ⚠️ 提及但未見完整文件 | 未知 | README 提及 Custom Gateway 可擴展至 MS Teams |
| WhatsApp | ❌ 不支援 | — | 未提及 |

---

## 3. 部署方式

### 安裝步驟

**方式 1: Helm Chart（推薦，Kubernetes）**
```bash
helm repo add openab https://openabdev.github.io/openab
helm repo update
helm install openab openab/openab \
  --set agents.kiro.discord.botToken="$DISCORD_BOT_TOKEN" \
  --set-string 'agents.kiro.discord.allowedChannels[0]=YOUR_CHANNEL_ID'
```

**方式 2: 原生 Kubernetes manifests**
```bash
kubectl create secret generic openab-secret --from-literal=discord-bot-token="your-token"
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/pvc.yaml
kubectl apply -f k8s/deployment.yaml
```

### 依賴項
- Kubernetes cluster（Helm 或原生 k8s）
- Discord Bot Token（需在 Developer Portal 啟用 Message Content Intent + Server Members Intent）
- 或 Slack Bot Token + App Token
- Coding CLI（Kiro CLI 預設內建於 Docker image）
- Custom Gateway 需獨立部署（如需 Telegram/LINE 等）

### 系統支援
- **Linux**: ✅（Docker/Kubernetes 原生）
- **macOS**: ⚠️ 未明確提及本地執行，但可透過 Docker
- **Windows**: ⚠️ 未明確提及，應可透過 Docker

### 首次認證
```bash
kubectl exec -it deployment/openab-kiro -- kiro-cli login --use-device-flow
kubectl rollout restart deployment/openab-kiro
```

---

## 4. 特殊/獨有能力

1. **ACP 協議原生支援**: 專門設計為 ACP（Agent Client Protocol）的橋接器，這是目前少數直接支援此標準的專案
2. **多 Agent 協作**: bot-to-bot messaging 支援多個 coding agent 在同一頻道協調工作
3. **Agent 控制回覆**: `[[reply_to:id]]` directive 讓 agent 可以選擇回覆特定訊息，在多 bot 頻道中保持清晰對話
4. **Edit-streaming**: 即時更新訊息內容（1.5 秒間隔），類似 ChatGPT 的串流效果但在 Discord/Slack
5. **可插拔 Agent 後端**: 不綁定特定 AI 服務，可自由切換 7+ 種 coding CLI
6. **Custom Gateway 架構**: 獨立的 gateway 服務讓 OAB 本身保持平台無關，gateway 負責所有平台認證
7. **語音訊息 STT**: 自動轉錄語音訊息，支援多種 STT 後端
8. **Session Pool 管理**: 自動管理每個 thread 的 CLI process 生命週期，支援 TTL 和最大 session 數

---

## 5. 活躍度數據

- **Stars**: 467（2026-04-03 建立至今約 6 週，成長快速）
- **Forks**: 119
- **Contributors**: 36+
- **Releases**: 100+（極高頻率，從 0.8.3-beta.5 到 beta.9 在一週內釋出 5 個版本）
- **最近 Release 頻率**: 每 1-2 天一個 beta release（最近 5 個 release 都在 2026-05-09 至 2026-05-13 之間）
- **最後 Push**: 2026-05-15（持續活躍）
- **Open Issues**: 71（相對較多，表示社群積極回報問題）
- **專案年齡**: 約 6 週（2026-04-03 創建）
- **評估**: 非常活躍的早期專案，release 極為頻繁，社群參與度高

---

## 6. 技術架構

### 語言與框架
- **核心**: Rust（951KB，佔比 >99%）
- **輔助**: Go Template（3.3KB，可能用於 Helm charts）、Dockerfile（2.6KB）
- **Custom Gateway**: 同為 Rust，使用 Cargo

### 主要模組
- **openab 核心**: Rust binary，ACP JSON-RPC 處理、Discord/Slack 連接、Session Pool 管理
- **Custom Gateway**: 獨立 Rust 服務，webhook 橋接，WebSocket 連接 openab
- **Helm Chart**: Kubernetes 部署配置（charts/openab/）
- **k8s manifests**: 原生 Kubernetes 部署檔案（k8s/）

### 架構模式
```
Chat Platform ←→ openab (Rust) ←→ Coding CLI (ACP stdio JSON-RPC)
                     ↑
              Custom Gateway (Rust) ←→ Webhook Platforms
```

- openab 作為中間層，左接聊天平台，右接 coding CLI
- Custom Gateway 為獨立服務，處理 webhook-based 平台
- openab 主動向 gateway 建立 outbound WebSocket，不需要 inbound port
- 每個 thread 對應一個 CLI session，透過 session pool 管理

### 設定格式
- TOML 格式（config.toml），支援環境變數展開
- 支援 Discord / Slack / Agent / Pool / Reactions 等區塊

---

## 原始引用

> "A lightweight, secure, cloud-native ACP harness that bridges Discord and any ACP-compatible coding CLI."

> "Pluggable agent backend — swap between Kiro CLI, Claude Code, Codex, Gemini, OpenCode, Copilot CLI via config"

> "Multi-agent collaboration — bot-to-bot messaging for coordinated workflows"

> "Agent-controlled reply-to — agents choose which message to reply to via [[reply_to:id]] directive"

> "Edit-streaming — live-updates the Discord message every 1.5s as tokens arrive"

> "OAB connects outbound to the gateway — no inbound ports or TLS required on OAB."

> "Voice message STT — auto-transcribes Discord voice messages via Groq, OpenAI, or local Whisper server"

> Inspired by: "sample-acp-bridge — ACP protocol + process pool architecture" and "OpenClaw — StatusReactionController emoji pattern"
