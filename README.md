# AI 模型與 Agent 筆記庫

AI 模型、Agent 工程與開發工具的中文筆記集，涵蓋模型原理與訓練、Claude Code／Codex 等 Agent 工具的使用與選型。以繁體中文撰寫。

> 共 23 篇筆記。點標題即可開啟對應文件。

## 學習資源

| 筆記 | 內容 |
|---|---|
| [AI 學習資源](docs/AI-Learning-Resources.md) | 學習路徑、課程、書籍、論文清單（對應本庫文件）、互動視覺化網站、史丹佛／MIT／清華／北大／浙大的大學公開課、官方文件、中文資源與持續追蹤的來源，並標示每項的驗證狀態 |

## 模型與訓練

| 筆記 | 內容 |
|---|---|
| [Scaling Laws](docs/Scaling-Laws.md) | 模型效能如何隨參數量、資料量、運算量變化的冪律關係 |
| [Post-Training](docs/Post-Training.md) | 預訓練之後的後訓練：讓模型更符合任務、偏好與安全需求 |
| [Transformer Attention](docs/Transformer-Attention.md) | MHA、MQA、GQA、MLA 等注意力強化機制與 KV cache 瓶頸 |
| [長上下文分析](docs/Long-Context-Note.md) | Lost in the Middle：為何模型容易遺失中段資訊 |
| [Claude 模型差異](docs/Claude-Model.md) | Sonnet／Opus／Fable 等模型的規格、價格與 API 差異 |
| [OpenAI 模型比較](docs/OpenAI-Model.md) | OpenAI 模型（API 版）的場景建議與比較 |

## Agent 與開發工具

| 筆記 | 內容 |
|---|---|
| [Agentic Engineering](docs/Agentic-Engineering.md) | Graph Engineering：把 Agent 執行流程建模為節點、狀態與轉移 |
| [AI Agent：運作模式、記憶規劃、Skill 與 MCP／RAG／Subagent／Hook／Plugin／CLAUDE.md／Memory／Workflow／Command／Rule／Settings／Tool／Prompt／Agent／Model／Context／Instruction](docs/AI-Agent.md) | 第 1 到 10 節：ReAct 迴圈（含實際執行的例子）與相關模式，推理強化（CoT、自我一致性）、先規劃（Plan-and-Execute、ReWOO、LLMCompiler）、反思（Self-Refine、Reflexion、評審循環）、搜尋（ToT、LATS）、CodeAct、工作流程、多 agent 與 Graph 的比較與選擇；第 11 到 17 節：記憶規劃，三層（工作、短期、長期）與三類（情節、語意、程序）、放在哪裡、寫入與取用、過期與壓縮、風險與決策圖；第 18 到 23 節：Skill 與 MCP 的差異、運作方式、比較、怎麼選與搭配、風險；第 24 到 28 節：RAG 與 Skill 的差異、比較、怎麼選與搭配、風險，以及 RAG、Skill、MCP 放在一起看；第 29 到 33 節：Skill 與 Subagent 的差異（同一個 context 與獨立 context）、比較、怎麼選與搭配、風險，以及 RAG、Skill、MCP、Subagent 四者放在一起看；第 34 到 38 節：Skill 與 Hook 的差異（建議與強制）、事件與阻擋、比較、怎麼選與搭配、風險，以及五者放在一起看；第 39 到 43 節：Skill 與 Plugin 的差異（內容與容器）、運作方式、比較、怎麼選與搭配（升級路徑）、風險，以及六者放在一起看；第 44 到 48 節：Skill 與 CLAUDE.md 的差異（常駐與按需）、載入時機與壓縮後的行為、比較、怎麼選與拆分、風險，以及七者依「何時進 context」放在一起看；第 49 到 53 節：Skill 與 Memory 的差異（做法與記得什麼）、auto memory 與 memory tool 的運作、比較、怎麼選與搭配（記憶畢業成 skill）、風險，以及八者依「誰寫、何時進 context」放在一起看；第 54 到 58 節：Skill 與 Workflow（指示與控制流）、Claude Code 的 Dynamic Workflow 怎麼運作、什麼時候一份 skill 不夠、風險，以及九者依「誰決定下一步」放在一起看；第 59 到 63 節：Skill 與 Command（自訂指令已併入 skill、`/` 後面的幾種東西、怎麼選與搬家、風險）；第 64 到 68 節：Skill 與 Rule（規定與做法、`.claude/rules/` 的 `paths:` 與載入時機、怎麼選與多人分工、風險）；第 69 到 73 節：Skill 與 Settings（給程式的設定與給模型的做法、`settings.json` 的層級與合併、permissions 評估順序、怎麼選與搭配、風險；Codex 只簡述）；第 74 到 78 節：Skill 與 Tool（能做的事與做法、載入 skill 是一次 `Skill` 工具呼叫、`allowed-tools` 是預先放行不是限制、API 與 Claude Code 內建工具、怎麼選與搭配、風險）；第 79 到 83 節：Skill 與 Prompt（使用者 prompt 與 system prompt、`--append-system-prompt` 與取代的差別、CLAUDE.md 與 skill 本文怎麼進對話、把反覆貼的 prompt 變成 skill、風險）；第 84 到 88 節：Skill 與 Agent（整個迴圈與它讀的做法、Claude Code 與 Agent SDK 的迴圈、skill 怎麼接上 agent、先決定要不要 agent、風險）；第 89 到 93 節：Skill 與 Model（skill 是模型的外掛、要在每個會用的模型上測、Claude Code 怎麼選模型與 skill／subagent 的 model 欄位、skill 要寫多細、風險；模型規格見 Claude-Model）；第 94 到 98 節：Skill 與 Context（工作空間與少放的設計、一個 skill 在 context 裡的一生：描述清單預算、本文留在對話、壓縮後保留多少、怎麼控制成本、風險）；第 99 到 103 節：Skill 與 Instruction（所有給模型的指示放在一張總表：system prompt、output style、CLAUDE.md、Rule、prompt、Skill、Subagent 定義各自誰寫、何時進、放哪一層；官方選擇表、風險）；論文與官方資料只讀到摘要，沒有實測比較 |
| [Claude Code CLI](docs/Claude-Code-CLI.md) | Claude Code 指令、旗標、斜線指令、Hooks、MCP、Plugin 的完整參考 |
| [Claude Code Context 組成](docs/Claude-Context.md) | 送給 LLM 的 context 如何組成、記憶（CLAUDE.md／auto memory／逐字稿）放在哪、彼此是否取代 |
| [偵錯送給 LLM 的 Context：Claude Code 與 Codex](docs/Context-Debugging.md) | 我們能不能看到最後送給模型的 context：四個層次（組成與用量、逐字稿與 log、結構化事件、請求本體），Claude Code 的 `/context`、`--debug-file`、OpenTelemetry 與 `OTEL_LOG_RAW_API_BODIES`，Codex 的 `debug prompt-input` 與 `[otel]`，兩者共通的 logging proxy，以及隱私風險；Codex 官方頁面未能開啟，只用搜尋摘要與本庫內容 |
| [建立公司內部 plugin](docs/Claude-Plugin-Internal.md) | 把 skill、agent、MCP、local knowledge 包成內部 plugin：結構、manifest、測試、發佈與全公司強制啟用 |
| [企業整合模型：RAG、MCP、流程與資源判斷](docs/Enterprise-AI-Integration.md) | 六個整合層次、八階段流程、RAG 與 MCP 怎麼接內部資料與系統、權限階梯、API／自架／微調的資源與成本判斷 |
| [企業知識庫：依知識型態分層的架構與選型](docs/Enterprise-Knowledge-Base.md) | 公司內有多個不同功能的知識庫（功能開發、issue 排查）時：依知識型態選機制（RAG、LLM Wiki＋案件資料庫、MCP／API 工具、程式碼搜尋、資料庫）、統一入口與閘道層、LLM Wiki 經驗層的運作與建好之後的分工、共同 metadata 與生命週期、知識回饋整理（收集、分類、審核、寫回、驗證）、導入順序與要避免的事；設計建議，不指定產品 |
| [Claude × React 本機開發](docs/Claude-React.md) | 在本機用 Claude Code 開發 React：CLAUDE.md、權限、dev server 與測試、Chrome 整合與 Playwright MCP、hooks、worktree 與 `/batch`、CI，以及用 Codex 做同樣的事（AGENTS.md、sandbox、Browser plugin）；區分官方功能與建議做法 |
| [Claude Code 多 Agent 與 Code Review](docs/Claude-Agent.md) | 平行工作方式選型、多 Agent code review、追蹤彙整，含 fastpath refcount 實戰範例 |
| [Claude Code Skill／Plugin 比較](docs/Claude-Code-Skills.md) | superpowers、planning-with-files 與 grill-me 的比較 |
| [Codex CLI](docs/CodeX-CLI.md) | OpenAI Codex CLI 的指令、sandbox、approval、設定的完整參考 |
| [Codex 多 Agent 與 Code Review](docs/CodeX-Agent.md) | Codex 的 Subagents、Cloud、`codex exec` 平行與 code review 做法 |
| [Python + OpenAI coredump 分析 Agent](docs/OpenAI-Python-Agent.md) | 以 Python 控制的 coredump 自動分析流程設計 |
| [LangChain、LangGraph 與 n8n：差異與怎麼選](docs/AI-Agent-Frameworks.md) | 三者不在同一層：LangChain（元件與 agent 建構，`create_agent` 跑在 LangGraph 上）、LangGraph（有狀態、可暫停續跑的編排執行期）、n8n（流程自動化平台，含人工核准與授權注意事項）；加上第四個選項「自寫迴圈或 Claude Agent SDK」；逐項比較、決策圖、n8n 在外層搭配 orchestrator 的架構、誤解與風險；官方頁面讀不到，只用搜尋摘要，沒有實測 |
| [Claude coredump 自動分析：工具選型](docs/Claude-Coredump-Agent.md) | 開發 coredump auto parser 時，Claude Code、n8n、LangChain、Claude SDK 等工具各自的角色、建議架構、成本估算與槓桿、訂閱／setup-token／API key／月度 credits 的差異、限制與決策、Jira 事件整合（含是否需要 n8n、Python 常駐服務、只用 Claude Code）、安全邊界與導入順序；區分官方、本庫設計與推論 |
| [Claude coredump parser 最小實作計畫](docs/Claude-Coredump-MVP.md) | 階段 0 到 2：案例集、用 Claude Code 互動驗證、Python ＋ Messages API 最小版本（3 個唯讀工具、CaseBudget、報告 schema、評測 harness）、驗收與閘門決策；不給準確率門檻，區分官方、本庫設計與推論 |
| [Claude coredump parser 範例程式碼](docs/Claude-Coredump-Code.md) | Jira webhook 到 Claude 工具迴圈再回寫 Jira 的可執行 Python 範例（約 660 行、24 個測試）；用真實 gdb 與 mock 驗證，標明未測真實 Jira 與 Claude API |
| [Claude coredump 案例庫：LLM Wiki 實作範例](docs/Claude-Coredump-Wiki.md) | 把 LLM Wiki 做成 coredump 案例庫的可執行 Python 範例（約 580 行、42 個測試）：簽章、頁面、propose 與人工核准、查詢五種狀態、lint、命令列；用真實 gdb 與 git 驗證，標明未測真實 Claude 改寫與真實 Jira |

## 其他

| 項目 | 說明 |
|---|---|
| [c-code-review/](c-code-review/SKILL.md) | C 程式碼審查用的 skill（`SKILL.md`） |
| [tools/](tools/README.md) | 把 `docs/` 轉成網頁的建置腳本 |

---

## 文件約定

- **放置**：筆記一篇一檔，平放在 `docs/`。
- **命名**：英文 Title-Case 加連字號，例如 `Scaling-Laws.md`、`Claude-Code-CLI.md`。
- **結構**：`# 標題` → 簡介 → 數字編號的 `## 1.`、`## 2.` 章節。
- **圖片**：放在 `docs/figures/`，筆記內以相對路徑引用，例如 `![說明文字](figures/example.svg)`，並寫完整的 alt 文字。
- **新增筆記時**：同步更新本 README 的對應分類表與上方的篇數。

## 文件撰寫原則

### 1. 能用圖就用圖

- 流程、分流、比較、選型、層次與時間順序，優先畫成圖，再用文字補充；表格留給需要逐項查閱的資料。
- 圖要能單獨讀懂：標題說明「這張圖在回答什麼」，不要只當裝飾。
- 流程圖一律畫成 SVG，**不要用 mermaid 區塊**：網頁版與部分檢視環境不會渲染，只會顯示原始碼。

### 2. 圖的規格

- 格式為 SVG，`viewBox` 寬 640，手機上由頁面內捲動，不撐破版面。
- 色彩使用 CSS 變數，同時支援淺色與深色模式；用顏色以外的線索（文字、形狀、標記）傳達意義，不單靠顏色。
- 每張圖都有 `<title>`、`<desc>`，筆記內的 alt 文字寫出圖中的重點，不只寫「示意圖」。
- 檔名為 `<文件前綴>-<主題>.svg`，全小寫，例如 `claude-agent-chooser.svg`；一張圖只講一件事。
- 圖放進筆記後，確認：淺色與深色都看得清楚、文字沒有超出框、桌機與手機都沒有橫向捲軸。

### 3. 內容要有依據

- **只畫文件裡已有的內容**：圖是整理既有論述，不在圖裡新增數字、名詞或結論。
- **示意圖要標明**：曲線、連線模式、head 對應等概念圖，在圖與文字中註明「示意」，不當實測數據。
- **沿用文件已有的標記**（如 ✅、🔎、⚠️、🛠），不要在同一份文件裡新增含義不同的符號。
- **不確定就標出來**：文件寫「未驗證」「未公開」「傳言」「未單列」的項目，圖中同樣標示，不補數字、不推測。
- **文件之間或文件內有矛盾時**，不在圖裡擅自擇一；在圖與 PR 說明中標出，由作者決定怎麼改。

### 4. 日期與時效

- 價格、模型清單、版本這類會變的資料，標明資料日期（如「資料日期：2026-07-12」），並盡量附官方來源。
- 只補圖、沒有更新內容時，在文件開頭加一行說明「新增了哪些圖示、數值未更新、資料日期仍為何時」，避免讀者誤以為內容已重新查證。
- 閉源或未公開的架構，只寫公開文件能確認的部分；「未公開」不等於「沒有」，也不等於「採用某項技術」。

### 5. 變更流程

- 一次變更一個主題，開分支、commit、開 PR；合併前由審閱者確認。
- 新增或刪除筆記時，同步更新本 README 的分類表與篇數。
- 刪除已合併的遠端分支由維護者處理。

## 閱讀方式

- **GitHub**：直接點上方連結，GitHub 會渲染 Markdown。
- **本機**：`git clone` 或 `git pull` 後，用 VS Code（`Ctrl/Cmd+Shift+V` 預覽）、Typora 或 Obsidian 開啟。
- **網頁版**：`tools/build_site.py` 可把 `docs/` 轉成含首頁索引與章節目錄導覽的靜態網頁，用法見 [tools/README.md](tools/README.md)。
