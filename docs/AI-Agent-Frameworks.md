# LangChain、LangGraph 與 n8n：差異與怎麼選

> 資料日期：2026-12-07；第 4.4 節（模型進步之後還需不需要 n8n）為 2026-12-20  
> 範圍：LangChain、LangGraph、n8n 三者各自是什麼、處在哪一層、差在哪裡、什麼時候選哪個，以及第四個選項：**不用框架**（自寫迴圈或 Claude Agent SDK）。不是教學，不含安裝與逐步操作；agent 的運作模式見 [AI-Agent](AI-Agent.md)，coredump 專案的選型見 [Claude-Coredump-Agent](Claude-Coredump-Agent.md)。  
> 讀法：**【官方】** 取自 LangChain、LangGraph、n8n 官方文件與官方儲存庫在搜尋結果中的摘錄；**這個環境連不上 `docs.langchain.com` 與 `docs.n8n.io`（網域無法解析），所以我沒有開啟任何官方頁面**；**【第三方】** 取自部落格與社群討論的搜尋摘要；**【本庫】** 取自本庫已整理的文件；**【整理】** 是我的歸納與比較；**【建議】** 是我的設計建議，**沒有實測**；**【推論】** 是我的類推；**【未驗證】** 是我沒有查證的部分。  
> ⚠️ **我沒有實際使用過這三個產品。** 功能描述只來自搜尋結果的摘要；這三者都更新很快（例如 LangChain 在 1.0 之後 agent 的建法與舊文章不同），版本、API 名稱與行為請以現行官方文件為準。比較表與選擇圖是整理與建議，沒有實測。**不寫價格**，授權只轉述官方文件摘要，不做法律判斷。

## 先看結論

- **三者不在同一層，不能直接比誰比較強**：LangChain 是元件與 agent 建構的函式庫；LangGraph 是 agent 的編排執行期；n8n 是流程自動化平台，AI Agent 只是其中一類節點（第 1 節）。
- **LangChain 與 LangGraph 不是二選一**：【官方】搜尋摘要說 LangChain 1.0 的 `create_agent` 跑在 LangGraph 的執行期上；LangGraph 也可以單獨使用，不需要 LangChain（第 2.1、2.2 節）。舊文章常說的「LangChain 是線性、LangGraph 才有迴圈」可能已過時（【推論】）。
- **LangGraph 適合**：多步驟、有分支與迴圈、要暫停等人批准、失敗後要從中途續跑的流程；代價是要先理解狀態、節點、邊（第 2.2 節）。
- **n8n 適合**：串很多外部系統、由事件觸發、要通知與人工核准、非工程師也要能調整流程的自動化；n8n 的授權是 fair-code，**要讀授權再決定**（第 2.3 節）。
- **三者都不替你強制預算與權限**：LangGraph 官方明說它不規定提示或 agent 架構；預算、工具權限與稽核要在你自己的工具層強制（第 4.3 節）。
- **不用框架也是選項**：自寫迴圈，或用 Claude Agent SDK（把 Claude Code 的迴圈、內建工具與 hooks 包成函式庫）；Anthropic 的建議是從簡單開始，需要時才增加複雜度（第 2.4 節、第 4 節）。
- **一種常見的搭配**：n8n 在外層負責觸發、通知、人工核准與回寫，中間是你自己的 orchestrator（自寫迴圈、Agent SDK 或 LangGraph 擇一）；**不要把分析迴圈拆進 n8n 節點**（第 4.2 節，【本庫】的設計建議，沒有實測）。
- **模型進步不會讓 n8n 變得多餘或必要**：模型改善的是中間的分析，n8n 的價值在外層的觸發、串接、核准與重試；要不要用看誰維護、串多少系統、誰改流程。AI 讓自己寫黏合程式更快，自己開發比以前更划算（第 4.4 節）。

---

## 1. 一句話差異

![圖：LangChain、LangGraph、n8n 三者在哪一層：n8n 是流程自動化平台，AI Agent 節點建在 LangChain 之上；LangChain 是元件與 agent 建構，create_agent 跑在 LangGraph 上；LangGraph 是 agent 編排執行期；最底層是模型 API 與你的工具；右邊是不用框架的做法：自寫迴圈與 Claude Agent SDK](figures/agent-frameworks-layers.svg)

| | **LangChain** | **LangGraph** | **n8n** |
|---|---|---|---|
| 一句話 | **元件與 agent 建構**：模型、工具、檢索的介面，以及建 agent 的函式（`create_agent`） | **agent 編排執行期**：用共用狀態、節點、邊描述流程，可暫停與續跑 | **流程自動化平台**：觸發、連接器、節點、人工核准；AI Agent 是其中一類節點 |
| 層次 | 函式庫（元件層） | 函式庫與執行期（編排層） | 平台（應用層） |
| 你怎麼定義流程 | 寫程式碼 | 寫程式碼（定義圖） | 在平台上組合節點（也有程式碼節點） |
| 它擅長 | 快速組出一個有工具的 agent | 有狀態、有分支與迴圈、要人介入、要續跑的流程 | 串系統、事件觸發、通知、核准、回寫 |

【整理】**它們回答不同的問題**：LangChain 是「怎麼組出 agent 的零件」；LangGraph 是「怎麼把多步驟流程變成可暫停、可續跑的狀態機」；n8n 是「怎麼把一堆系統用事件串起來，包含一些 AI 步驟」。

---

## 2. 三者各自是什麼

### 2.1 LangChain

【官方】搜尋摘要（LangChain v1 發佈說明與公告，**沒有開啟完整頁面**）：

- `create_agent` 是 LangChain 1.0 建 agent 的標準做法，取代 `langgraph.prebuilt.create_react_agent`；LangGraph 的發佈說明標示後者已棄用，改用 LangChain 的版本。
- `create_agent` **跑在 LangGraph 的執行期上**，因此內建持久化與串流等能力。
- **middleware 是主要的客製點**：在 agent 迴圈的每個步驟都有 hook；內建 human-in-the-loop、摘要（summarization）、個資遮蔽（PII redaction）等 middleware，也可以自己繼承 `AgentMiddleware` 寫。
- 官方宣告 1.0 是第一個穩定版，**到 2.0 之前不做破壞性變更**（這是官方的承諾說法，我沒有核對）。

【第三方】多篇文章（搜尋摘要）用「LangChain 像管線、LangGraph 像有狀態系統」來區分兩者，並給出「要 while 迴圈或暫停等人輸入就用 LangGraph」這類經驗法則。【推論】既然 1.0 的 agent 已經跑在 LangGraph 上，這類**舊的二分法可能已不完全成立**；讀 1.0 之前的文章要留意日期。

### 2.2 LangGraph

【官方】搜尋摘要（LangGraph 概覽頁、GitHub README 與 FAQ，**沒有開啟完整頁面**）：

- 定位是**低階（low-level）的編排框架與執行期**，用於長時間執行、有狀態的 agent；流程用**共用狀態、節點、邊**組成的圖來定義。
- 核心能力：**durable execution**（可靠執行）、串流、**human-in-the-loop**。
- **持久化**：每一步的狀態存成 checkpoint，失敗或暫停後可以從中途續跑；human-in-the-loop 可以暫停、檢視或編輯狀態，再繼續。
- **不規定提示或 agent 架構**。
- FAQ：MIT 授權的開源函式庫，可免費使用；**不需要 LangChain**。

【第三方】一篇 2026 年的指南（搜尋摘要）提到，開發時用記憶體內的 checkpointer，正式環境改用 Postgres 或 Redis 的版本（**類別名稱以官方文件為準**）；多篇文章說 LangGraph 的學習曲線較陡，要先理解狀態機與 reducer。

【本庫】[AI-Agent](AI-Agent.md) 第 8.3 節：把流程明確建模成節點、狀態與條件轉移，由程式碼控制，模型只負責其中幾個節點，並有明確的終止狀態；[Agentic-Engineering](Agentic-Engineering.md) 的 Graph Engineering 是同一個方向。

【整理】LangGraph 的價值是**有狀態與可中斷續跑**。它**沒有**替你定義預算、工具權限與稽核；這些要放在你的工具層（見第 4.3 節）。

### 2.3 n8n

【官方】搜尋摘要（n8n 官方儲存庫 README、官方文件頁面的搜尋摘錄，**沒有開啟完整頁面**）：

- **定位**：README 目前自稱「fair-code platform to build and deploy AI agents and workflows」；可自架，也有雲端版。整合數量隨版本不同（目前的 README 寫 1,500 個以上，較舊的鏡像寫 400 個以上），我沒有核對最新數字。
- **AI Agent**：舊版 README 說 n8n 的 LangChain 節點讓你在流程中組出 AI 功能，並可選擇 agent、LLM、memory 等；即 **n8n 的 AI 節點是建在 LangChain 之上**。Tools Agent 節點可以接聊天模型（搜尋摘要列出 OpenAI、Groq、Mistral、Anthropic、Microsoft Foundry）、工具與 memory 子節點；官方文件說 **memory 子節點不跨 session 保存**。
- **人工核准（human review）**：在 AI Agent 與某個工具的連線上加「Add human review step」，可透過 Chat、Slack、Telegram 等管道通知審核者；審核者看到 AI 想用哪個工具、帶什麼參數；**核准才執行，拒絕就取消**；可套用到所有工具，或只套用到指定的工具；官方建議在 system prompt 裡說明哪些工具需要核准，以及被拒絕時怎麼處理。這個功能在 n8n 2.6（2026-01-26）推出。
- **授權**：README 說是 **fair-code**，以 Sustainable Use License 與 n8n Enterprise License 發佈。官方授權文件摘要：**自架版**可用於自己的內部商業用途，或非商業與個人用途；散布限於免費、非商業的分享；**販售的產品或服務，其價值全部或大部分來自 n8n 的功能時，不在授權內**；雲端版另有訂閱條款；邊界案例要寫信詢問 n8n。**我沒有讀授權原文，不做法律判斷**；是否符合你們對「開源」的定義，以及你們的用法算不算內部用途，請讀授權原文或詢問 n8n。

【第三方】n8n 社群的一則討論（單一使用者回報）說，同一個「人工核准後執行工具」的流程，在 2.6.0 可以運作，在 2.27.5 卻出現核准後工具結果沒有回到 agent 的情形，並附有繞過的做法；**這只是一位使用者的回報與社群的診斷，不是 n8n 官方說法，我沒有核對**。它說明的是：**行為會隨版本改變，上線前要在你的版本上實測**。

【本庫】[Claude-Coredump-Agent](Claude-Coredump-Agent.md) 第 8、9.2 節（標明為【推論】，沒有查 n8n 文件）：n8n 適合接收 webhook、丟進佇列、回寫 Jira、通知與人工核准；**不建議把分析迴圈拆成多個節點**，因為預算、狀態與工具權限會散落在流程圖裡，難以硬性強制與稽核；[CodeX-CLI](CodeX-CLI.md) 也把 webhook、重試、併發、timeout、成本預算與回寫 Jira 交給 n8n、CI 或 queue worker。

### 2.4 第四個選項：不用框架

**自寫迴圈**（【本庫】[Claude-Coredump-Agent](Claude-Coredump-Agent.md)、[Claude-Coredump-Code](Claude-Coredump-Code.md)）：自己的 orchestrator ＋ 模型 API ＋ 受控的工具；狀態、預算、重試、權限與稽核都自己控制。代價是要自己寫狀態保存與續跑。

**Claude Agent SDK**（【本庫】[Claude-Agent](Claude-Agent.md) §1.6）：把 Claude Code 的核心（agent 迴圈、內建工具、context 管理、hooks、subagents）包成函式庫，讓你在自己的程式與基礎設施裡跑 agent；它和 API SDK 裡幫你跑工具迴圈的 Tool Runner 是不同的東西。

【官方】Anthropic 的建議是**從簡單開始，需要時才增加複雜度**（本庫 [AI-Agent](AI-Agent.md) §8.1，搜尋摘錄）。【推論】框架多一層抽象，也多一層版本風險與除錯成本（本庫 Claude-Coredump-Agent 的判斷，沒有實測）。

---

## 3. 逐項比較

【整理】依上面的資料整理，**沒有實測**；各格若寫「未查」就是我沒有查證。

| 面向 | LangChain | LangGraph | n8n | 自寫迴圈／Claude Agent SDK |
|---|---|---|---|---|
| 解決什麼 | 快速組出有工具的 agent | 有狀態、可暫停續跑的多步驟流程 | 串系統、事件觸發、通知、核准 | 完全自己掌控，或直接用 Claude Code 的迴圈 |
| 流程怎麼定義 | 程式碼；agent 迴圈由 `create_agent` 提供 | 程式碼定義圖（狀態、節點、邊） | 平台上組合節點 | 程式碼 |
| 狀態與續跑 | 透過底層的 LangGraph | 每步 checkpoint，可暫停與續跑 | 以 workflow 執行為單位；agent 的 memory 不跨 session | 自己存（例如 jobs 表） |
| 人工核准 | middleware 內建 human-in-the-loop | 暫停、檢視或編輯狀態、再繼續 | 在工具連線上加人工審核步驟 | 自己做；高風險動作要人核准（本庫設計） |
| 迴圈與分支 | `create_agent` 的 agent 迴圈 | 條件邊，允許有環 | 節點與分支（細節未查）；也可用 AI Agent 節點 | 自己寫 |
| 部署與維運 | 函式庫，隨你的服務 | 函式庫（官方另有託管與部署平台，我沒查，未涵蓋） | 自架或雲端版；多維運一個平台 | 隨你的服務 |
| 授權 | 未查 | MIT（官方 FAQ 摘要） | fair-code，Sustainable Use License（見 2.3） | SDK 的條款未查 |
| 學習成本 | 較低（【推論】） | 較高：要懂狀態機（【第三方】） | 低程式碼上手快；進階仍要寫程式碼（【推論】） | 取決於你的團隊 |
| 版本與變動風險 | 1.0 前後差異大；官方承諾 1.0 後無破壞性變更 | 與 LangChain 連動（`create_react_agent` 已棄用） | 版本間行為會變（單一使用者回報，第 2.3 節） | 自己控制 |
| 預算、權限、稽核 | 框架不替你強制 | 框架不替你強制 | 流程圖裡難以集中強制（本庫判斷） | 在你的工具層強制 |
| 適合誰維護 | 工程師 | 工程師 | 工程師與非工程師（【推論】） | 工程師 |

---

## 4. 怎麼選與搭配

![圖：框架還是自己寫：怎麼選：流程固定、串 API 與通知用 n8n 或簡單腳本；非工程師要調整流程、連很多 SaaS 用 n8n；一個 agent 加幾個工具用 LangChain 的 create_agent 或直接用模型 API；多步驟、分支、暫停等人批准、失敗續跑用 LangGraph；團隊已熟 LangGraph 可取代自寫狀態機；要 Claude Code 的迴圈用 Claude Agent SDK；預算權限稽核要硬性強制用自寫 orchestrator；還在原型先用最簡單的做法](figures/agent-frameworks-choose.svg)

### 4.1 先問五個問題（【建議】）

| 問題 | 傾向 |
|---|---|
| 流程是固定的，還是要模型動態決定？ | 固定 → 工作流程（n8n 或程式碼串接）；動態 → agent 迴圈（見 [AI-Agent](AI-Agent.md) §8.1） |
| 要不要暫停等人批准、失敗後從中途續跑？ | 要 → LangGraph 的 checkpoint，或 n8n 的人工審核步驟，或自己存狀態 |
| 誰來維護這個流程？ | 工程師 → 程式碼（LangGraph、自寫）；非工程師也要調整 → n8n |
| 要連多少外部系統？ | 很多 SaaS 與事件來源 → n8n 的連接器；少數內部系統 → 程式碼 |
| 預算、權限、稽核要不要硬性強制？ | 要 → 自寫 orchestrator，在工具層強制；框架不替你做 |

### 4.2 搭配方式

![圖：n8n 在外、orchestrator 在中間：事件來源進入 n8n，n8n 負責觸發、通知、人工核准與回寫，只呼叫 orchestrator 的 API；orchestrator 負責狀態、預算、重試、工具權限與稽核，可用自寫迴圈、Claude Agent SDK 或 LangGraph 擇一實作；再往下是受控工具與模型 API](figures/agent-frameworks-arch.svg)

| 組合 | 做法 | 備註 |
|---|---|---|
| **n8n ＋ 自己的 orchestrator** | n8n 接事件、通知、核准、回寫；分析迴圈放在你的程式裡；n8n **只呼叫 orchestrator 的 API，不直接呼叫模型** | 【本庫】Claude-Coredump-Agent 的架構；【推論】沒有實測 |
| **LangGraph 當 orchestrator 的狀態機** | 團隊已熟 LangGraph 時，用它取代自寫狀態機；預算與安全限制仍要在你們的工具層強制 | 【本庫】Claude-Coredump-Agent §8 |
| **n8n 的 AI Agent 節點做原型** | 先用節點快速驗證流程，再決定要不要搬進程式碼 | 【建議】；搬移前先確認預算與權限怎麼強制 |
| **LangChain 元件 ＋ 自寫迴圈** | 只借用元件，迴圈與狀態自己控制 | 【推論】；各元件的現況我沒查 |
| **Claude Agent SDK ＋ n8n** | SDK 在你的服務裡跑 agent，n8n 在外層觸發與通知 | 【推論】 |

### 4.3 選擇時的取捨（【建議】）

- **先用最簡單的做法**：能用固定流程就不要用自由的 agent 迴圈；能用幾十行程式碼就不要先引入框架（Anthropic 的建議，本庫 AI-Agent §8.1）。
- **框架幫不了最關鍵的部分**：預算、工具權限、稽核與資料邊界，要在你自己的工具層強制；LangGraph 官方也說它不規定提示或架構。
- **n8n 放在流程的頭尾，不放在分析的中間**：頭尾是觸發、通知、核准、回寫；中間的迴圈交給你能硬性控制的程式。
- **有人工核准需求時，先確認它在你的版本上能運作**：n8n 的人工核准在不同版本的行為可能不同（第 2.3 節）；LangGraph 的暫停與續跑要連 checkpointer 的儲存一起設計。
- **先決定資料能不能離開公司**：n8n 自架要計入維運成本；雲端版與外部模型 API 都涉及資料外送（【本庫】Claude-Coredump-Agent：dump 不能離開公司時，要先決定模型來源）。
- **釘住版本、讀發佈說明**：這三者都更新很快；升級前看發佈說明，並用你自己的測試案例驗證。

### 4.4 模型進步之後，還需要 n8n 嗎？（【整理】與【建議】，沒有實測）

**短答：模型進步主要改變流程中間的分析與推理，不太改變外層的系統工程。** n8n 的價值本來就在外層（觸發、串接系統、通知、人工核准、重試），所以要不要用 n8n，看的是誰維護、要串多少系統、誰要改流程，和模型強不強關係不大。

![圖：模型進步之後哪些變了、哪些沒變：有幫助的是流程中間的分析推理與工具呼叫、寫串接程式更快、少用固定步驟的條件節點；沒解決的是外層的觸發排隊重試、憑證權限稽核、每案成本上限去重與必要檢查、誰維護；結論是要不要 n8n 看誰維護、串多少系統、誰改流程，分析迴圈放在自己能控制的程式裡](figures/agent-frameworks-model-progress.svg)

| 模型進步**有幫助**的 | 模型進步**沒解決**的 |
|---|---|
| 分析、推理、工具呼叫更準 | 事件從哪裡觸發、怎麼排隊、失敗怎麼重試 |
| 寫串接程式更快：像本庫 [Claude-Coredump-Code](Claude-Coredump-Code.md) 這種 webhook 接收端加 Jira 回寫的程式（約 660 行），現在可以請 AI 寫出初版（【推論】） | 憑證放哪、誰有權限、稽核紀錄 |
| 可以少用一些固定步驟的條件判斷節點 | 每案的成本上限、去重、一定要執行的檢查 |
| | 誰來維護、出事時誰處理 |

**反而變了的一點**（【推論】）：不用 n8n 時要自己寫的黏合程式碼，現在 AI 寫得很快，所以**自己開發比以前更划算**；但寫完之後的維運仍然要有人負責。

| 情況 | 傾向 |
|---|---|
| 要串很多系統，而且 n8n 有現成連接器 | n8n |
| 流程常改，而且由非工程師調整（通知對象、核准流程） | n8n |
| 公司已經在用 n8n，有人維護 | n8n |
| 團隊有工程師，流程不常改 | 自己開發 |
| 只串少數幾個系統 | 自己開發：一個 Python 常駐服務加一張 jobs 表就夠（[Claude-Coredump-Agent](Claude-Coredump-Agent.md) §9.3） |
| 每案預算、權限、資料不能出公司要硬性控制 | 自己開發：這些本來就要寫在自己的程式裡，n8n 不替你強制 |
| 已經有 job queue 或 CI worker | 自己開發：多一個平台就多一份維運 |
| 有授權顧慮 | n8n 是 fair-code 授權，商用前先讀條款（第 2.3 節） |

**不論選哪個**：外層用 n8n 或自己寫都可以；中間的分析放在你自己的程式（加 Claude API 或 `claude -p`），**不要把分析迴圈拆進 n8n 節點**（第 4.2 節）；先用最少的元件跑通，真的需要再加 n8n。

**另一個選項**（【本庫】[Claude-Coredump-Agent](Claude-Coredump-Agent.md) §9.5）：Claude Code 的 Routine 可以用 API 或排程觸發，取代 n8n 的部分角色；但它跑在 Anthropic 雲端、需要 claude.ai 訂閱、有每日執行配額，資料也會離開公司，企業內部部署要先評估。

---

## 5. 常見誤解與風險

### 5.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「LangChain 與 LangGraph 二選一」 | 1.0 的 `create_agent` 跑在 LangGraph 上；LangGraph 也可以單獨使用，不需要 LangChain（【官方】搜尋摘要） |
| 「LangGraph 比 LangChain 高階」 | 官方稱 LangGraph 是**低階**框架與執行期；它給你的是控制權，不是更多現成功能 |
| 「LangChain 只能做線性流程，要迴圈就得換 LangGraph」 | 這是舊文章的說法；1.0 的 `create_agent` 本身就是 agent 迴圈（【推論】，舊文章是否仍準確請看日期） |
| 「用了框架，預算與權限就有保障」 | 框架不替你強制；LangGraph 官方明說不規定提示或 agent 架構（【官方】搜尋摘要） |
| 「n8n 是開源，隨便用」 | 官方自稱 fair-code，授權是 Sustainable Use License 與 Enterprise License；**自架在內部使用與販售以 n8n 為主體的產品，條件不同**，要讀授權原文 |
| 「n8n 的 AI Agent 節點可以取代我的分析迴圈」 | 本庫的判斷是**不建議**：預算、狀態與權限會散落在流程圖裡，難以硬性強制與稽核（【本庫】Claude-Coredump-Agent，【推論】） |
| 「人工核准一旦設好就一定運作」 | 行為會隨版本改變（第 2.3 節的單一回報）；上線前在你的版本上實測 |
| 「這三個我都懂了」 | 本文只讀到搜尋摘要；實際使用前請讀官方文件並做小規模實驗 |

### 5.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **版本與 API 變動** | 【官方】搜尋摘要：`create_react_agent` 已被 `create_agent` 取代；【第三方】n8n 的核准行為在不同版本有差異的單一回報 | 釘住版本；升級前讀發佈說明；用自己的測試案例回歸 |
| **抽象層與除錯** | 【推論】框架多一層抽象；出錯時要同時理解框架與模型呼叫 | 先用最小範例；保留完整的請求與回應紀錄 |
| **自架 n8n 的憑證與網路邊界** | 【推論】n8n 會保存各系統的憑證，並對外接 webhook | 把它當成需要維運與稽核的服務；最小權限；限制對外暴露 |
| **授權風險** | 【官方】搜尋摘要：販售的產品或服務若價值主要來自 n8n，不在授權內 | 讀授權原文；邊界案例直接詢問 n8n；公司的法務確認 |
| **checkpoint 裡的敏感資料** | 【推論】LangGraph 的 checkpoint 會存每一步的狀態，可能含客戶資料或憑證 | 規劃儲存的權限、加密與保留期限；不要把機密放進狀態 |
| **預算與權限散落** | 【本庫】把分析迴圈拆進 n8n 節點，預算、狀態與權限會散落在流程圖裡 | 迴圈放在你的程式；n8n 只做頭尾 |
| **資料外送** | 雲端版 n8n 與外部模型 API 都涉及資料離開公司 | 先確認資料分級；必要時自架或選可留在公司內的模型來源 |
| **人工核准被繞過或失效** | 【推論】核准的判斷依賴系統提示與設定；設定錯誤或版本問題可能讓流程卡住或誤執行 | 核准流程要有逾時與預設拒絕；上線前測拒絕與逾時的情況 |

---

## 6. 與本庫其他文件的關係

| 主題 | 關係 | 來源 |
|---|---|---|
| **工作流程與 agent 的區分、Graph** | 工作流程由程式碼編排；agent 由模型動態決定；LangGraph 屬於圖與狀態機這一類 | 【本庫】[AI-Agent](AI-Agent.md) 第 8 節 |
| **Graph Engineering** | 把執行流程建模為節點、狀態與轉移，適合長時間與需人工核准的任務 | 【本庫】[Agentic-Engineering](Agentic-Engineering.md) |
| **coredump 專案的選型** | n8n 放頭尾、LangChain／LangGraph 不當起點、Jira 整合是否需要 n8n | 【本庫】[Claude-Coredump-Agent](Claude-Coredump-Agent.md) 第 8、9.2 節 |
| **Claude Agent SDK 與 Managed Agents** | 用 API 自建 agent 的兩種做法 | 【本庫】[Claude-Agent](Claude-Agent.md) §1.5、§1.6 |
| **Codex 的外部編排** | `codex exec` 不是常駐 listener，webhook、重試、併發、預算要由 n8n、CI 或 worker 負責 | 【本庫】[CodeX-CLI](CodeX-CLI.md) |
| **課程** | Hugging Face Agents Course 涵蓋 LangGraph | 【本庫】[AI-Learning-Resources](AI-Learning-Resources.md) |
| **Skill、MCP、Hook 等擴充機制** | 這些是 Claude Code 的擴充；這三個框架是否支援 MCP、怎麼接，我**沒有查證**，本文不涵蓋 | 【未驗證】 |

---

## 7. 驗證說明與限制

- **沒有實測。** 我沒有安裝或使用過 LangChain、LangGraph 或 n8n；比較表（第 3 節）、選擇圖與搭配（第 4 節）是整理與建議。
- **沒有開啟任何官方頁面。** `docs.langchain.com` 與 `docs.n8n.io` 在這個環境無法解析（讀取時回傳「找不到主機」），所以所有【官方】內容都只是搜尋結果的摘錄；我沒有改動環境的網路設定。
- **LangChain／LangGraph**：1.0 的 `create_agent`、middleware、`create_react_agent` 棄用、LangGraph 的定位與 checkpoint 來自搜尋摘要；「1.0 後無破壞性變更直到 2.0」是官方宣告，我沒有核對；LangChain 的授權、LangGraph 的託管與部署平台我沒有查。
- **n8n**：人工核准的步驟與發佈版本（2.6）、memory 不跨 session、授權的摘要來自搜尋摘要；整合數量隨版本不同、我沒有核對最新數字；Tools Agent 支援的模型清單以官方為準。授權的說法**不是法律意見**。
- **第三方資料**（部落格與社群）彼此說法不完全一致，其中有些是舊版本的描述；n8n 版本行為差異只有**單一使用者的回報**，診斷未核對。
- **本庫的內容**（Claude-Coredump-Agent、Claude-Agent、AI-Agent）標明了各自的證據等級；n8n 與 LangChain 的判斷在 Claude-Coredump-Agent 裡本來就標【推論】，我沿用，沒有重新驗證。
- **第 4.4 節（模型進步之後還需不需要 n8n）** 是整理與建議，沒有新查官方頁面；「自己開發比以前更划算」是推論，沒有成本數據；Routine 的限制取自本庫 Claude-Coredump-Agent §9.5。
- **「舊文章的二分法可能已過時」「學習成本」「自架 n8n 的憑證」「checkpoint 含敏感資料」「核准被繞過」是我的類推**，沒有找到專門的來源。
- **不涵蓋**：價格與方案、LangSmith 與可觀測性、LangGraph 的託管平台、n8n 的節點與連接器逐項介紹、其他框架（LlamaIndex、AutoGen、CrewAI、OpenAI Agents SDK 等）、MCP 的支援狀況、效能與成本比較。

---

## 8. 參考

**【官方】（只讀到搜尋摘要，沒有開啟完整頁面）**

- [LangGraph overview（Docs by LangChain）](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangChain and LangGraph v1 release notes](https://docs.langchain.com/oss/python/releases-v1)、[LangChain and LangGraph Agent Frameworks Reach v1.0 Milestones（LangChain Blog）](https://blog.langchain.com/langchain-langgraph-1dot0)
- [LangGraph Platform FAQ（Docs by LangChain）](https://docs.langchain.com/langgraph-platform/faq)
- [Human-in-the-loop for AI tool calls（n8n Docs）](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/)
- [Tools Agent（n8n Docs）](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/tools-agent)
- [Sustainable Use License（n8n Docs）](https://docs.n8n.io/n8n-community-license/sustainable-use-license)、[License FAQ（n8n Docs）](https://docs.n8n.io/n8n-community-license/community-license/license-faq)
- [n8n-io/n8n（GitHub）](https://github.com/n8n-io/n8n)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [LangChain vs LangGraph: 4 key differences and when to use each（Towards Data Science）](https://towardsdatascience.com/langchain-vs-langgraph-4-key-differences-and-when-to-use-each/)
- [LangChain vs LangGraph: Which framework for which agent workflow（Composio）](https://composio.dev/blog/langchain-vs-langgraph-which-framework-for-which-agent-workflow)
- [Checkpointing is where while-loop agents break（DEV Community）](https://dev.to/creeta/checkpointing-is-where-while-loop-agents-break-30p2)
- [Human Review before AI Tool works in n8n 2.6.0 but does not execute the tool in 2.27.5（n8n Community）](https://community.n8n.io/t/human-review-before-ai-tool-works-in-n8n-2-6-0-but-does-not-execute-the-tool-in-2-27-5-hitl/304110)（單一使用者回報）

**【本庫】**

- [AI-Agent](AI-Agent.md) 第 8 節、[Agentic-Engineering](Agentic-Engineering.md)、[Claude-Coredump-Agent](Claude-Coredump-Agent.md) 第 8、9.2 節、[Claude-Coredump-Code](Claude-Coredump-Code.md)、[Claude-Agent](Claude-Agent.md)、[CodeX-CLI](CodeX-CLI.md)、[AI-Learning-Resources](AI-Learning-Resources.md)
