# Hermes Agent 研究報告

## 基本資訊

| 項目 | 數值 |
|------|------|
| Stars | 152,148 |
| Forks | 24,183 |
| Watchers | 587 |
| Open Issues | 11,542 (total issues: 3,972 via GraphQL; REST API reports 11,542 including PRs) |
| 建立日期 | 2025-07-22 |
| 最後 Push | 2026-05-16 |
| 主要語言 | Python |
| 授權 | MIT License |
| 描述 | "The agent that grows with you" / "The self-improving AI agent — creates skills from experience, improves them during use, and runs anywhere" |
| PyPI 套件名 | `hermes-agent` |
| 最新版本 | v0.13.0 (2026-05-07) — "The Tenacity Release" |

---

## 1. 核心功能（詳細列出）

### 自我學習與記憶系統
- **Agent-curated memory**：agent 自動整理記憶，定期 nudge 使用者確認
- **Autonomous skill creation**：完成複雜任務後自動生成可重用技能
- **Skill self-improvement**：技能在使用過程中自我改進
- **FTS5 session search**：全文搜索歷史對話，搭配 LLM summarization
- **agentskills.io 開放標準**：技能可透過 Skills Hub 共享
- **Cross-session recall**：跨 session 記憶延續
- **User modeling via Honcho**：使用者行為建模

### Terminal / 執行環境
- **7 種 terminal backends**：local, Docker, SSH, Singularity, Modal, Daytona, Vercel Sandbox
- Serverless 選項（Modal, Daytona）閒置時自動休眠以節省成本
- 支援 $5 VPS 到 GPU cluster 的各種環境

### 工具與自動化
- **70+ 內建工具**（docs 頁面數據；README 提到 40+，可能文件更新較慢）
- **MCP server 整合**：支援 SSE transport、OAuth forwarding、image result handling
- **Cron 排程器**：自然語言設定排程任務，支援 script-only `no_agent` mode
- **Parallel subagent spawning**：平行產生子 agent 處理工作流
- **Multi-agent Kanban board**（v0.13.0 新增）：多 agent 協作看板，含 heartbeat、zombie detection、retry budgets
- **Persistent Goals (`/goal`)**（v0.13.0 新增）：跨對話輪次保持目標焦點

### 多媒體能力
- **Voice memo transcription**：語音轉文字，跨平台延續
- **TTS（文字轉語音）**：支援 Edge TTS、ElevenLabs、OpenAI、MiniMax
- **Image generation**：整合 fal 等 provider
- **Video generation**：影片生成工具
- **Video analysis**（v0.13.0）：多模態模型影片分析
- **xAI Custom Voices**（v0.13.0）：聲音克隆

### 瀏覽器與網頁
- Browser tools（CamoFox 瀏覽器、CDP tool）
- Computer use tool
- Web search（多 provider：Exa, Firecrawl, parallel-web）

### 開發者工具
- Post-write syntax linting（Python, JSON, YAML, TOML）
- Trajectory export / compression
- Batch processing runner
- OSV 安全性檢查
- Mixture of Agents tool

### 其他
- Context files 持久化專案指引
- Clarify tool（向使用者提問澄清）
- Home Assistant 整合
- Microsoft Graph 整合
- Feishu（飛書）文件與雲端硬碟整合
- Spotify 插件
- Google Meet 插件
- Todo / Kanban 工具

---

## 2. 頻道/平台支援

README 提到支援 Telegram, Discord, Slack, WhatsApp, Signal, CLI。文件頁面聲稱 20+ 平台。根據程式碼分析：

### 核心平台（內建於 tui_gateway）
| 平台 | 狀態 |
|------|------|
| CLI / TUI | ✅ 完整支援 |
| Web Dashboard | ✅ 完整支援 |
| Telegram | ✅ 完整支援 |
| Discord | ✅ 完整支援 |
| Slack | ✅ 完整支援 |
| WhatsApp | ✅ 完整支援 |
| Signal | ✅ 完整支援 |

### 插件平台（plugins/platforms/）
| 平台 | 狀態 |
|------|------|
| Google Chat | ✅ v0.13.0 新增（第 20 個平台） |
| Microsoft Teams | ✅ 插件形式 |
| LINE | ✅ 插件形式 |
| IRC | ✅ 插件形式 |
| SimpleX | ✅ 插件形式 |
| Matrix | ⚠️ 文件提及但未在程式碼目錄中直接確認 |

### 其他整合
| 平台 | 狀態 |
|------|------|
| Feishu（飛書） | ✅ 工具形式（文件/雲端硬碟存取） |
| Google Meet | ✅ 插件形式 |
| Spotify | ✅ 插件形式 |

> 注意：docs 聲稱 20+ 平台，程式碼中可確認約 12-15 個。其餘可能透過 MCP 或第三方 plugin 實現。v0.13.0 引入 "pluggable surfaces" 架構，允許第三方擴充平台。

---

## 3. 部署方式

### 安裝方式

**pip 安裝（推薦）：**
```bash
pip install hermes-agent
hermes postinstall  # 可選：bootstraps Node.js, browser engines, ripgrep, ffmpeg
```

**一鍵安裝腳本（Linux/macOS/WSL2）：**
```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
```

**Windows（PowerShell，Early Beta）：**
```powershell
irm https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.ps1 | iex
```

### 系統需求
- Python 3.11+
- Git（git-based installer）
- 自動安裝：uv, Node.js v22, ripgrep, ffmpeg

### 平台支援
| 平台 | 狀態 |
|------|------|
| Linux | ✅ 完整支援 |
| macOS | ✅ 完整支援 |
| WSL2 | ✅ 完整支援 |
| Windows (Native) | ⚠️ Early Beta（Dashboard chat terminal 僅 WSL2） |
| Android (Termux) | ✅ 自動偵測 |
| NixOS/Nix | ✅ 支援 |

### 核心依賴（pyproject.toml 摘要）
- openai, python-dotenv, fire, httpx, rich, tenacity, pyyaml, ruamel.yaml, requests, jinja2, pydantic
- prompt_toolkit（互動式 CLI）
- croniter（排程）
- psutil（跨平台 process 管理）
- 可選：anthropic, exa-py, firecrawl-py, parallel-web, fal-client, edge-tts, modal, daytona

### Docker 部署
- 提供 Dockerfile 和 docker-compose.yml
- 7 種 terminal backend 包含 Docker 作為執行環境

### 初始設定
```bash
hermes setup   # 互動式設定 LLM provider
hermes model   # 選擇模型
hermes tools   # 啟用/停用工具
hermes gateway # 啟動 messaging gateway
hermes doctor  # 診斷問題
```

---

## 4. 特殊/獨有能力

以下是 Hermes Agent 相對於其他 AI agent 的獨特功能：

1. **Autonomous Skill Creation & Self-Improvement**：完成任務後自動產生可重用技能，且技能在使用中會自我改進。這是核心差異化功能。

2. **Skills Hub (agentskills.io)**：開放技能市集，社群可共享和發現技能，採用開放標準。

3. **200+ 模型支援**：透過 OpenRouter 等支援超過 200 種 LLM，可用 `hermes model` 即時切換，無需改程式碼。支援 Anthropic、OpenAI、Google（Gemini native + Cloud Code）、Bedrock、LM Studio 等。

4. **7 種 Terminal Backend**：local, Docker, SSH, Singularity, Modal, Daytona, Vercel Sandbox — 遠超多數 agent 的部署靈活度。

5. **OpenClaw Migration Path**：提供從 OpenClaw/ClawdBot/MoltBot 的完整遷移工具（`hermes claw migrate`），自動匯入 persona、記憶、技能、API keys。

6. **Multi-Agent Kanban**（v0.13.0）：多 agent 協作看板，含 heartbeat 監控、zombie 偵測、自動 retry — 接近生產級多 agent 編排。

7. **Persistent Goals**：`/goal` 指令讓 agent 在多輪對話中保持對目標的專注（"Ralph loop"）。

8. **Pluggable Surfaces**（v0.13.0）：第三方可開發新的 messaging 平台整合，無需修改核心程式碼。

9. **i18n 國際化**：靜態訊息翻譯為 7 種語言（中文、日文、德文、西班牙文、法文、烏克蘭文、土耳其文）。

10. **Supply Chain Security 意識**：所有核心依賴精確 pin 版本（==X.Y.Z），對應 "Mini Shai-Hulud worm" 事件的防禦措施。

---

## 5. 活躍度數據

| 指標 | 數值 |
|------|------|
| Stars | 152,148 |
| Forks | 24,183 |
| Contributors | ~1,124 |
| Total Commits | ~8,454 |
| Open Issues + PRs | 11,542 |
| 最後 Push | 2026-05-16（今天） |
| 建立日期 | 2025-07-22（約 10 個月前） |

### Release 頻率（近 5 個 release）
| 版本 | 日期 | 間隔 |
|------|------|------|
| v0.13.0 | 2026-05-07 | 7 天 |
| v0.12.0 | 2026-04-30 | 7 天 |
| v0.11.0 | 2026-04-23 | 7 天 |
| v0.10.0 | 2026-04-16 | 3 天 |
| v0.9.0 | 2026-04-13 | — |

**結論**：極度活躍。每週發布一個新版本，10 個月內累積 152K stars、1,124 contributors、8,454 commits。這是目前成長最快的 AI agent 開源專案之一。

---

## 6. 技術架構

### 語言與框架
- **主要語言**：Python（3.11+）
- **前端/TUI**：Node.js 22（web dashboard、TUI gateway）
- **套件管理**：uv（Python）、npm（Node.js）
- **建置系統**：setuptools

### 主要模組結構
```
hermes-agent/
├── agent/              # 核心 agent 邏輯
│   ├── transports/     # LLM provider adapters (Anthropic, Bedrock, Codex, Gemini, etc.)
│   ├── memory_manager.py
│   ├── context_engine.py
│   ├── prompt_builder.py
│   ├── skill_commands.py
│   ├── curator.py      # 記憶整理
│   └── lsp/            # Language Server Protocol
├── tools/              # 70+ 工具實作
│   ├── browser_*.py    # 瀏覽器工具
│   ├── computer_use/   # Computer use
│   ├── environments/   # 7 種 terminal backends
│   ├── mcp_tool.py     # MCP 整合
│   ├── skill_manager_tool.py
│   └── ...
├── plugins/            # 插件系統
│   ├── platforms/      # 額外平台（Google Chat, Teams, LINE, IRC, SimpleX）
│   ├── memory/
│   ├── image_gen/
│   ├── video_gen/
│   ├── spotify/
│   ├── google_meet/
│   └── ...
├── tui_gateway/        # Messaging gateway server
├── skills/             # 內建技能
├── optional-skills/    # 可選技能（Shopify, here.now, etc.）
├── cron/               # 排程系統
├── providers/          # LLM provider configs
├── web/                # Web dashboard
├── ui-tui/             # TUI 介面
├── scripts/            # 安裝腳本
└── pyproject.toml      # Python 套件定義
```

### LLM Provider Adapters
- `anthropic_adapter.py` — Anthropic Claude
- `bedrock_adapter.py` — AWS Bedrock
- `codex_responses_adapter.py` — OpenAI Codex/Responses API
- `gemini_native_adapter.py` — Google Gemini Native
- `gemini_cloudcode_adapter.py` — Google Cloud Code
- `chat_completions.py` — OpenAI-compatible API（含 OpenRouter 200+ 模型）
- `lmstudio_reasoning.py` — LM Studio 本地模型

### 關鍵技術特徵
- **Prompt caching**（`prompt_caching.py`）
- **Rate limit tracking**（`rate_limit_tracker.py`）
- **Credential pooling**（`credential_pool.py`）
- **Context compression**（`context_compressor.py`, `trajectory_compressor.py`）
- **Tool guardrails**（`tool_guardrails.py`）
- **Path security**（`path_security.py`）
- **Secret redaction**（`redact.py`）
- **Tirith security**（`tirith_security.py`）

---

## 原始引用

> "The self-improving AI agent built by Nous Research" — README

> "Agent-curated memory with periodic knowledge nudges" — README

> "Autonomous skill generation after complex tasks" — README

> "FTS5 session search paired with LLM summarization" — README

> "Compatible with agentskills.io open standard" — README

> "Runs on $5 VPS, GPU clusters, or serverless infrastructure" — README

> "Seven terminal backends: local, Docker, SSH, Singularity, Modal, Daytona, Vercel Sandbox" — README

> "200+ models via OpenRouter, plus Nous Portal, NovitaAI, NVIDIA NIM, OpenAI, and custom endpoints" — README

> "Google Chat joins as the 20th messaging platform. The system now supports 'pluggable surfaces' for third-party providers without modifying core code." — v0.13.0 Release Notes

> "only packages used by EVERY hermes session belong here. Anything that's provider-specific belongs in an extra and gets lazy-installed via `tools/lazy_deps.py` when the user picks that backend. Smaller `dependencies` = smaller blast radius for the next supply-chain attack." — pyproject.toml comment

> "This was tightened on 2026-05-12 in response to the Mini Shai-Hulud worm hitting mistralai 2.4.6 on PyPI" — pyproject.toml comment

---

*研究日期：2026-05-16*
*資料來源：GitHub repo, README.md, pyproject.toml, release notes, official docs (hermes-agent.nousresearch.com)*
