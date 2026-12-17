# AI Agent：運作模式、記憶規劃、Skill 與 MCP／RAG／Subagent／Hook／Plugin／CLAUDE.md／Memory／Workflow／Command／Rule／Settings／Tool／Prompt／Agent／Model／Context／Instruction

> 資料日期：2026-12-06（第 1 到 53 節）；2026-12-07（第 54 到 58 節）；2026-12-10（第 59 到 63 節）；2026-12-16（第 64 到 73 節）；2026-12-17（第 74 到 103 節）  
> 範圍：LLM agent 的十九個設計面向。**第 1 到 10 節：運作模式**，推理與行動怎麼組合：ReAct 與它的前後左右，包含推理強化、先規劃、反思與修正、搜尋、程式碼當行動，以及系統層的工作流程、多 agent 與圖。**第 11 到 17 節：記憶規劃**，要記什麼、放在哪一層、怎麼寫入與取用、怎麼更新與遺忘、風險。**第 18 到 23 節：Skill 與 MCP**，兩者的差異、運作方式、怎麼選與搭配、風險。**第 24 到 28 節：RAG 與 Skill**，兩者的差異、比較、怎麼選與搭配、風險，以及 RAG、Skill、MCP 放在一起看。**第 29 到 33 節：Skill 與 Subagent**，兩者的差異、運作方式、比較、怎麼選與搭配、風險，以及 RAG、Skill、MCP、Subagent 四者放在一起看。**第 34 到 38 節：Skill 與 Hook**，兩者的差異（建議與強制）、運作方式、比較、怎麼選與搭配、風險，以及五者放在一起看。**第 39 到 43 節：Skill 與 Plugin**，兩者的差異（內容與容器）、運作方式、比較、怎麼選與搭配、風險，以及六者放在一起看。**第 44 到 48 節：Skill 與 CLAUDE.md**，兩者的差異（常駐與按需）、載入時機與壓縮後的行為、比較、怎麼選與拆分、風險，以及七者依「何時進 context」放在一起看。**第 49 到 53 節：Skill 與 Memory**，兩者的差異（做法與記得什麼）、auto memory 與 memory tool 怎麼運作、比較、怎麼選與搭配（記憶畢業成 skill）、風險，以及八者依「誰寫、何時進 context」放在一起看。**第 54 到 58 節：Skill 與 Workflow**，兩者的差異（指示與控制流）、Claude Code 的 Dynamic Workflow 怎麼運作、比較、怎麼選（什麼時候一份 skill 不夠）與搭配、風險，以及九者依「誰決定下一步、何時進 context」放在一起看；通用的 workflow 只簡述。**第 59 到 63 節：Skill 與 Command**，兩者的差異（自訂指令已併入 skill，單檔與目錄）、`commands/*.md` 怎麼運作、`/` 後面的幾種東西（內建指令、skill、workflow、其他來源）、怎麼選與搬家、風險，以及 Command 在總表裡放哪；內建指令與 Codex 的 custom prompts 只簡述。**第 64 到 68 節：Skill 與 Rule**，兩者的差異（規定與做法；`.claude/rules/` 的位置、`paths:` 與載入時機）、比較、怎麼選與搭配（含多人分工）、風險，以及 Rule 與 CLAUDE.md、Skill、Hook 放在一起看；Cursor 的 rules 與 Codex 只簡述。**第 69 到 73 節：Skill 與 Settings**，兩者的差異（給程式的設定與給模型的做法；誰讀、能不能強制）、`settings.json` 的層級與合併、permissions 的評估順序、Settings 怎麼管 Skill、比較、怎麼選與搭配、風險，以及 Settings 放在哪一類；Codex 的 `config.toml` 只引用本庫簡述。**第 74 到 78 節：Skill 與 Tool**，兩者的差異（能做的事與做法；載入 skill 本身是一次 `Skill` 工具呼叫）、API 層的工具呼叫與 Claude Code 的內建工具、`allowed-tools` 是預先放行不是限制、比較、怎麼選與搭配、風險，以及 Tool 放在哪一類；MCP 工具與其他產品只簡述。**第 79 到 83 節：Skill 與 Prompt**，兩者的差異（一次性的需求、基礎指示與可重用的做法）、Claude Code 的 system prompt 旗標（附加與取代）、CLAUDE.md 與 skill 本文怎麼進對話、比較、怎麼選與搭配（把反覆貼的 prompt 變成 skill）、風險，以及 Prompt 放在哪一類；提示詞工程技巧與其他產品不涵蓋。**第 84 到 88 節：Skill 與 Agent**，兩者的差異（整個迴圈與它讀的做法）、Claude Code 與 Agent SDK 的迴圈怎麼運作、Skill 怎麼接上 Agent、比較、怎麼選（先決定要不要 agent，再決定一個 agent 掛很多 skill 或拆成專門 agent）、風險，以及 Agent 放在哪一層；Subagent 與其他產品只簡述或引用。**第 89 到 93 節：Skill 與 Model**，兩者的差異（決定做得到多好與決定做法對不對；skill 是模型的外掛，效果取決於底下的模型）、Claude Code 怎麼選模型與 skill、subagent 的模型欄位、Skill 要寫多細（依模型與任務脆弱度）、比較、怎麼選與搭配、風險，以及 Model 放在哪一層；模型規格與價格不涵蓋，見 [Claude-Model](Claude-Model.md)。**第 94 到 98 節：Skill 與 Context**，兩者的差異（工作空間與少放的設計）、一個 skill 在 context 裡的一生（描述清單的預算、本文留在對話、壓縮後保留多少）、怎麼控制成本、比較、風險，以及 Context 放在哪一層；底層的注意力機制與 context 的組成不涵蓋，見 [Transformer-Attention](Transformer-Attention.md) 與 [Claude-Context](Claude-Context.md)。**第 99 到 103 節：Skill 與 Instruction**，把「所有給模型的指示」放在一張總表裡看：system prompt、output style、CLAUDE.md、Rule、你的 prompt、Skill、Subagent 定義各自誰寫、何時進 context、放在哪一層；官方 output styles 頁面的選擇表、output style 與 subagent 定義怎麼運作、怎麼選、風險，以及所有指示依「誰保證、何時進來」放在一起看；提示詞撰寫技巧不涵蓋。不是產品清單，產品與平行工作方式見 [Claude-Agent](Claude-Agent.md)；也**不是**硬體記憶體（GPU／RAM）的容量估算，那部分見 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §7.5 與 [Transformer-Attention](Transformer-Attention.md)。  
> 讀法：**【論文】** 取自論文的搜尋結果摘要（**我沒有開啟論文全文**）；**【官方】** 取自 Anthropic、MCP 規格網站或 OpenAI 官方文件的搜尋結果摘錄（**沒有開啟完整頁面**；Claude Code 的 workflows、skills、commands、memory、plugins-reference、settings、permissions、tools-reference、tool use 概覽、cli-reference、memory、how Claude Code works、Agent SDK、兩篇 Anthropic 工程部落格、skill 撰寫最佳實務、model-config、sub-agents、context window、costs 與 output styles 頁面例外，見第 104.10、104.11、104.12、104.13、104.14、104.15、104.16、104.17、104.18、104.19 節），或 claude-api 技能文件；**【第三方】** 取自 OWASP、Snyk、BeyondTrust、Palo Alto Networks、PromptArmor、Red Hat 與部落格等非廠商文章的搜尋結果摘要（**沒有開啟全文**）；**【本庫】** 取自本庫已整理的文件；**【實測】** 是在本庫工作區真的跑過的指令與輸出（只有第 2.2 節的例子）；**【整理】** 是我的歸納與比較；**【建議】** 是我的設計建議，**沒有實測**；**【推論】** 是我的類推；**【未驗證】** 是我憑記憶寫的，沒有查證。  
> ⚠️ **運作模式部分**：「所有模式」做不到，這裡收的是文獻與實務上常被命名的模式，不保證完整；**各模式沒有跨模式的實測比較**，論文數字都是**當時模型與基準**的結果，不能直接搬到現在的模型。  
> ⚠️ **記憶規劃部分**：沒有跑過任何記憶系統的實驗，規劃步驟、決策圖與風險對策都是依文獻與本庫已有內容整理的設計建議；產品功能（memory tool、context editing、compaction）變動快，名稱、beta 標頭與是否正式推出請以[官方文件](https://platform.claude.com/docs)為準，我查到的資料之間**有不一致**（見第 104.2 節）。  
> ⚠️ **Skill 與 MCP 部分**：這兩者的功能、欄位、規格版本變動很快；我只讀到官方文件與第三方文章的搜尋摘要，沒有開啟完整頁面，也沒有實際建一個 MCP server 或 skill 來測。比較表與選擇圖是整理與建議，不是實測。  
> ⚠️ **RAG 與 Skill 部分**：只讀到 RAG 原論文、Anthropic contextual retrieval、PoisonedRAG 與 agentic search 相關文章的搜尋摘要，沒有開啟全文；agentic search 的說法多來自部落格，沒有官方頁面確認。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Subagent 部分**：Claude Code 的 subagent 細節主要取自本庫 Claude-Context、Claude-Agent、Claude-Plugin-Internal 已整理的內容（標 ✅ 的是官方文件在當時的內容）；官方頁面與 Anthropic 多 agent 研究文章只讀到搜尋摘要，沒有開啟完整頁面；我沒有實際建立或比較 subagent 與 skill。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Hook 部分**：Hook 的事件、類型、exit code 與設定主要取自本庫 Claude-Code-CLI 十七（該文件標明哪些事件的可阻擋性未驗證）與 Claude-Context 已整理的內容；官方 hooks 文件與 Agent SDK hooks 只讀到搜尋摘要，沒有開啟完整頁面；安全面的說法多來自第三方文章與二手報導，未核對漏洞細節；我沒有實際寫或測試過 hook。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Plugin 部分**：Plugin 的結構、命名空間、manifest、發佈與強制啟用主要取自本庫 Claude-Plugin-Internal、Claude-Context、Claude-Code-Skills 已整理的內容（標 ✅ 的是官方文件在當時的內容）；官方 plugins 概覽與安全說明只讀到搜尋摘要，沒有開啟完整頁面；安全面的案例來自第三方研究與二手報導，未核對原文；我沒有實際建立或安裝過 plugin。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 CLAUDE.md 部分**：載入時機、位置、`paths:`、壓縮後行為與 AGENTS.md 的規則主要取自本庫 Claude-Context、Claude-Code-Skills 已整理的內容（標 ✅ 的是官方文件在當時的內容）；官方 memory 頁面只讀到搜尋摘要，沒有開啟完整頁面；第三方部落格的說法互有出入，未核對；我沒有量測過 CLAUDE.md 長度或位置對遵守程度的影響。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Memory 部分**：auto memory 的位置、載入、開關與壓縮後行為主要取自本庫 Claude-Context 已整理的內容（標 ✅ 的是官方文件在當時的內容）；API memory tool 與官方 memory 頁面只讀到搜尋摘要，沒有開啟完整頁面，且各頁面對狀態與操作的寫法有出入；我沒有找到官方對「放 memory 還是放 skill」的選擇規則，判斷與「記憶畢業成 skill」的流程是我的設計建議，沒有實測。  
> ⚠️ **Skill 與 Workflow 部分**：Claude Code Dynamic Workflow 的定義、啟動方式、確認提示、並行與總量上限、儲存位置與失敗恢復，取自官方 workflows 頁面（本次有開啟，但是經抓取工具摘要，不是逐字核對）與本庫已整理的內容；沒有執行過任何 workflow，也沒有比較 skill 與 workflow 的實際結果；狀態（beta 或正式）、worktree 隔離與 hook 是否對 workflow 內的 agent 觸發，我沒有查到，標為【未驗證】。通用 workflow 與 n8n、LangGraph 只簡述。比較表與選擇圖是我的歸納與建議。  
> ⚠️ **Skill 與 Command 部分**：「自訂指令已併入 skill」「較舊的格式仍有效」「新做請用 skill」「frontmatter 相同，除了 name 與 paths」取自官方 skills 頁面的逐字部分；frontmatter 表、參數、shell 注入、優先序表與 context 預算只讀到抓取工具的摘要，不是逐字核對。沒有建立或搬移過任何 command 或 skill。第三方文章說 `commands/` 在某版本棄用，與官方頁面不符，我沒有解決，標為【未驗證】；個人層級位置、單檔 command 在 plugin 的命名空間、MCP 提示的命名也沒有核對。Codex 的 custom prompts 只來自搜尋摘要（官方頁面連不上）。搬家步驟與選擇圖是我的歸納與建議。
> ⚠️ **Skill 與 Rule 部分**：Claude Code `.claude/rules/` 的位置、`paths:` 寫法、載入時機、優先序與 `claudeMdExcludes` 取自官方 memory 頁面（本次有開啟，約 72% 逐字，其餘為摘要）；壓縮後的行為、大小上限與 `InstructionsLoaded` 只讀到摘要；我沒有建立或測試過任何 rule 檔。rule 檔是否支援 `@` 匯入、是否列在 `/context`、Skill 的 `paths` 載入時機與 plugin 能否帶 rules，我沒有查到。Cursor 的 rules 沒有查證。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Settings 部分**：Claude Code `settings.json` 的檔案位置、層級與優先序、清單合併、嚴格 JSON 取自官方 settings 頁面（本次完整逐字讀到）；permissions 的評估順序與「由程式執行」取自官方 permissions 頁面（約 82% 逐字，其餘為摘要）；與 skill、記憶、hook 有關的鍵只讀到 settings-reference 索引表的一句話，細節沒有讀到；`Skill(name)` 權限規則的寫法沒有驗證。我沒有建立或測試過任何設定檔。Codex 的 `config.toml` 只引用本庫，官方頁面連不上，優先序與 skill 啟用鍵沒有查證。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Tool 部分**：API 層工具呼叫的說法取自官方 tool use 概覽（完整讀到）；Claude Code 內建工具、`ToolName(specifier)` 規則格式與 subagent 工具解析取自官方 tools-reference（前約 4 萬字元逐字，其餘為摘要）；`allowed-tools` 的語意與「MCP skill 忽略這些欄位」取自 skills 頁面，前者為摘要；我沒有定義過工具或觀察過 `Skill` 工具的實際請求。MCP 工具的命名與載入細節、`Skill` 工具的載入機制沒有查到；Codex 等其他產品沒有查證。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Prompt 部分**：system prompt 旗標、取代與附加的後果、預設只建一次、CLAUDE.md 以 user message 傳送取自官方 cli-reference 與 memory 頁面（完整逐字）；skill 本文進對話與壓縮後重新附上取自 skills 頁面（前約 8 萬字元逐字）；API 層與角色提示取自 Prompting best practices（前約 4 萬字元逐字）。skill 本文的訊息角色、用 `--system-prompt` 取代時 CLAUDE.md 是否載入，官方沒有說明；我沒有實際用過這些旗標。提示詞工程技巧不涵蓋，Codex 等其他產品沒有查證。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Agent 部分**：迴圈、回合、結束條件與上限取自官方 how Claude Code works 與 Agent SDK 的 agent-loop 頁面（完整讀到）；Skill 在 SDK 的載入方式取自 Agent SDK skills 頁面（完整讀到）；agent 與 workflow 的定義、skill 與 agent 的關係取自兩篇 Anthropic 工程部落格（完整讀到，通則性文章，2024-12 與 2025-10）。Agent SDK 我沒有實際跑過；skill 描述放在哪一層，部落格與 Claude Code 文件的說法不一致，我不斷言；Codex、LangGraph、n8n 等沒有查證。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Model 部分**：skill 要在每個會用的模型上測、簡潔、自由度、500 行取自官方 skill 撰寫最佳實務（完整逐字）；別名、設定模型的優先序、`availableModels` 取自 model-config 頁面（前約 4 萬字元逐字）；subagent 的 `model` 欄位與順序取自 sub-agents 頁面（逐字部分）；skill 的 `model` 與 `effort` 欄位、effort 等級只讀到摘要，是否只影響「該回合」沒有逐字確認。我沒有在不同模型上比較過 skill；模型規格與價格不涵蓋，別名對應會隨版本改變；Codex 等沒有查證。比較表與選擇圖是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Context 部分**：描述清單預算（context window 的 1%）、每個描述 1,536 字元、本文生命週期與壓縮後 5,000／25,000 的上限取自官方 skills 頁面（兩段逐字讀完）；壓縮後什麼留下取自官方 context window 頁面（完整逐字）；成本與控制方式取自官方 costs 頁面（完整逐字）；context 的定義與「有限資源」取自 Anthropic 部落格（非預先核准來源，通則性文章）。我沒有量測實際的 token 數；`SLASH_COMMAND_TOOL_CHAR_BUDGET` 的預設值沒有查到；context window 頁面的 token 數是示意範例；Codex 等沒有查證。比較表與控制表是整理與建議，沒有實測。  
> ⚠️ **Skill 與 Instruction 部分**：各種指示的選擇表、output style 的運作取自官方 output styles 頁面（完整逐字）；CLAUDE.md 是 context 而非強制設定取自官方 memory 頁面（前約 4 萬字元逐字）；subagent 定義本文是它的 system prompt 與預載 skill 取自官方 sub-agents 頁面（前約 4 萬字元逐字，subagent 收到哪些內容的完整清單為摘要）。官方沒有說模型怎麼在各層指示之間權衡；「Instruction」是我的整理用泛稱，官方不是這樣分類；Codex 與 Cursor 等沒有查證。比較表與選擇圖是整理與建議，沒有實測。  

## 先看結論

**運作模式（第 1 到 10 節）**

- **ReAct 是基礎**：模型先想（Thought）、做一個動作（Action）、看結果（Observation），再想下一步，迴圈到完成（第 2 節）。現在常見的「工具呼叫迴圈」本質上就是它的原生版本（【推論】，第 2.3 節）。
- **其他模式大多是在 ReAct 外面加東西**：加**計畫**（Plan-and-Execute、ReWOO、LLMCompiler）、加**反思**（Self-Refine、Reflexion、評審循環）、加**搜尋**（ToT、LATS）、換**行動的形式**（CodeAct），或改成**由程式碼組合**（工作流程、多 agent、Graph）。
- **能事先寫死流程，就不要用自由的 agent 迴圈**：Anthropic 的建議是從簡單開始，需要時才增加複雜度（【官方】）。
- **每多一種機制，就多一種成本與失敗方式**：模型呼叫變多、延遲變長、要有可靠的成敗訊號才能反思、搜尋要能評分。選擇方式見第 9 節的決策圖。
- **護欄不能省**：最大輪數、成本預算、重複動作偵測、高風險動作的人工核准（【建議】，第 2.4 節）。

**記憶規劃（第 11 到 17 節）**

- **模型本身沒有跨呼叫的記憶。** 每次呼叫，模型只看得到送進去的內容；所謂「記憶」，都是**把資料存在模型外面，要用時再放回 context**（第 11 節）。
- **記憶分三層**：工作記憶（context window）、短期（這次 session）、長期（跨 session 的外部儲存）；**內容分三類**：情節、語意、程序（第 22 節）。
- **長期記憶放哪裡，看資料量與查法**：量少的規則用檔案；量大且問法不固定用向量檢索；要精確篩選與權限用資料庫；要累積成可審核的知識用 Wiki（第 13 節、第 15 節決策圖）。
- **規劃的重點是「寫入」，不是「儲存」**：誰能寫、寫什麼、要不要審核、什麼時候過期。記錯的東西會被一再取用，比沒有記憶更糟（第 14 節、第 16 節）。
- **context 滿了的壓縮與清除，不等於長期記憶**：重要事實要先寫出去，再清掉（第 14.5 節）。
- **記憶是攻擊面**：被寫進去的錯誤或惡意內容，會在之後每次取用時影響行為；要把「寫入」當成有權限的動作（第 16 節）。

**Skill 與 MCP（第 18 到 23 節）**

- **Skill 給「怎麼做」的知識與流程，MCP 給「能連到什麼」的連線與能力**；兩者最後都變成 context 裡的內容（第 18 節）。
- **載入方式不同**：Skill 的描述常駐、本文按需載入、腳本在 context 外執行；MCP 在 Claude Code 是工具名稱常駐、完整 schema 延後，回傳進 context（第 19 節）。
- **常一起用**：MCP 提供連線，Skill 記錄怎麼用；**一定要發生的事，靠 hook 或權限設定，不是靠這兩者**（第 21 節）。
- **兩者都是注入面**：第三方 skill、MCP 的工具描述與回傳都要當不可信輸入（第 22 節）。

**RAG 與 Skill（第 24 到 28 節）**

- **RAG 取回「知識」，Skill 載入「做法」**：RAG 依查詢取片段，放進這次要用的事實；Skill 依任務載入整份指示，放進這類事怎麼做（第 24 節）。
- **前置工作與更新方式不同**：RAG 要建索引、重新索引才更新；Skill 改檔案即可，不必建索引（第 25.3 節）。
- **參考資料只有幾頁，放 Skill 的附帶檔就好**；要精確字串，不要只靠向量檢索；agent 也可以不用 RAG，改用 grep 這類即時搜尋（第 26 節、第 25.1 節）。
- **三者不在同一個層次**：RAG 是怎麼找內容、MCP 是怎麼接系統、Skill 是怎麼做好；常見組合是 Skill 寫查法，RAG 或 MCP 取內容（第 28 節）。
- **風險**：知識庫被汙染、權限外洩、引用舊版；Skill 放進機密或與被汙染的檢索連鎖放大（第 27 節）。

**Skill 與 Subagent（第 29 到 33 節）**

- **一個是內容，一個是執行者**：Skill 是載入**同一個 context** 的一份指示，由原本的 agent 讀了再做，會增加主 context；Subagent 是**另開一個 context** 的另一個 agent，只有摘要回來（第 29 節）。
- **Subagent 看不到主對話歷史**，只有你交辦的任務訊息、CLAUDE.md、git 狀態與預載的 skill；所以任務訊息要寫清楚（第 30.2 節、第 32.2 節）。
- **派工有成本**：Anthropic 描述自家多 agent 系統約用到一般對話 15 倍 token（內部評估，條件未核對）；小任務直接做，旁支輸出很多或要平行才派（第 31 節）。
- **常搭配**：Subagent 預載 Skill、Skill 啟動多個 Subagent（第 31.1 節）。
- **風險**：摘要失真、權限預設繼承、外部內容的注入經摘要被「洗白」（第 32 節）。

**Skill 與 Hook（第 34 到 38 節）**

- **Skill 是建議，Hook 是強制**：Skill 是給模型讀的指示，由模型詮釋、結果會變；Hook 是事件觸發的程式，由 harness 在 context 外執行、不經模型判斷（第 34 節）。
- **Hook 只能擋「可阻擋」的事件**：例如 `PreToolUse` 可擋，`PostToolUse` 時工具已執行，來不及擋（第 35.2 節）。
- **常搭配**：Skill 教怎麼做，Hook 驗證有沒有做、擋下違規；簡單的禁止先考慮權限設定（第 36 節）。
- **Hook 是任意程式碼**，以你的權限執行；外來 repo 帶的 hook 設定要先審查；擋過頭、太慢、輸出格式錯也是風險（第 37 節）。
- **五者不在同一個層次**：RAG、Skill、MCP、Subagent、Hook 回答不同的問題（第 38.1 節）。

**Skill 與 Plugin（第 39 到 43 節）**

- **一個是內容，一個是容器**：Skill 是一份給模型讀的指示；Plugin 是把 skills、agents、hooks、MCP 等包成可安裝單位的打包與分發層，不是更強的 Skill（第 39 節）。
- **Plugin 多了命名空間、版本、安裝與強制啟用**：plugin 裡的 skill 叫 `/plugin名:skill名`；有 `version` 與 `userConfig`；管理員可用 managed settings 強制啟用（第 40.2 節）。
- **什麼時候打包**：只有自己或同一個 repo 用，單獨的 skill 就夠；第二個 repo 需要同樣的設定、或要一起帶 hook 與 MCP，才打包成 plugin（第 41 節）。
- **Plugin 本身不另佔 context**，但裡面的 skill 描述照常常駐，裝越多累加越多（【推論】與本庫，第 40.3 節）。
- **風險是整包的**：hook、stdio MCP、`bin/` 都以你的權限執行；marketplace 只是目錄，不代表審查過；安裝前要讀 `hooks/hooks.json`、`.mcp.json`、`bin/`（第 42 節）。
- **六個名詞不在同一個層次**：前五個是內容或能力的種類，Plugin 是打包發出去的方式（第 43.1 節）。

**Skill 與 CLAUDE.md（第 44 到 48 節）**

- **兩者都是被模型讀的指示文字，差別在「什麼時候進 context」**：CLAUDE.md 常駐，每次請求都付費；Skill 只有名稱與描述常駐，本文按需載入（第 44 節）。
- **兩者都是建議，不是強制**：官方把 CLAUDE.md 當 context，不是強制設定；要強制用 hook 或權限設定（第 47 節）。
- **放哪邊**：永遠要遵守的規則與 Claude 同一個慣例錯了兩次的，寫進 CLAUDE.md；只有部分任務才需要的流程、或你第三次貼同一份流程，存成 Skill（第 46.1 節）。
- **CLAUDE.md 太長就拆**：先刪，流程搬到 Skill，只對某些檔案適用的搬到 rules，個人偏好搬到 `CLAUDE.local.md`；`@` 匯入不省 context（第 46.2 節）。
- **壓縮後不是都還在**：根 CLAUDE.md 與無條件 rules 會重新注入；子目錄 CLAUDE.md 與有 `paths:` 的 rules 會被摘要掉（第 45.2 節）。
- **七者依「何時進 context」排**，一張表看完（第 48.1 節）。

**Skill 與 Memory（第 49 到 53 節）**

- **載入方式很像，差別在誰寫、寫什麼、怎麼更新**：Skill 是人寫的做法（程序性記憶）；Memory（以 auto memory 為例）是 Claude 自己累積的偏好、慣例與專案心得（語意與情節）（第 49 節）。
- **auto memory 在本機，不跨機器**，與 CLAUDE.md 互補、共用同一個 context 預算；不載入 subagent；你可以檢視、編輯與刪除（第 50.2 節）。
- **API memory tool 是 client-side**：儲存與路徑驗證由你的應用程式負責（第 50.2 節）。
- **反覆出現的記憶，人審後整理成 Skill，再刪掉記憶條目**（【建議】，第 51.2 節）；個人偏好不要寫進共享的 skill。
- **記憶是攻擊面**：記錯、過時、被注入的內容會被一再取用；來源不可信的內容不要直接寫入（第 52 節）。
- **八者依「誰寫、何時進 context」排**，一張表看完（第 53.1 節）。

**Skill 與 Workflow（第 54 到 58 節）**

- **差別在「誰決定下一步」**：Skill 是 Claude 照著做的指示，由模型逐輪詮釋；Claude Code 的 Dynamic Workflow 是 Claude 寫的 JavaScript 腳本，由 runtime 在背景執行，腳本決定下一步、派哪些 subagent、何時結束（第 54 節）。
- **兩者都能存成 `/名稱`，但本質不同**：看起來像不代表機制相同；workflow 存成指令後仍是腳本（第 55.2 節）。
- **Workflow 的中間結果在腳本變數，不進你的 context**；預設同時最多 16 個 agent，單次最多 1,000 次 agent 呼叫；執行中不接受使用者輸入（第 55.2 節）。
- **什麼時候一份 skill 不夠**：單位太多、不能漏、要重跑與恢復、彙整方式要固定；需要判斷、規模小、要邊做邊討論的，留在 skill（第 56.2 節）。
- **風險**：成本倍增、Bypass 與 `-p` 不問就開跑、腳本是程式碼要審、平行 agent 沒有可靠的隔離（【未驗證】）、彙整時洗白；hook 是否適用沒有查到（第 57 節）。
- **九者依「誰決定下一步、何時進 context」排**，一張表看完（第 58.1 節）。

**Skill 與 Command（第 59 到 63 節）**

- **這組不是兩個不同的機制**：【官方】自訂指令（`.claude/commands/*.md`）已併入 skill，兩種放法都建立同名指令，運作相同；官方稱 command 是較舊的格式、仍有效，**沒有說棄用**（第 59 節）。
- **差別在格式與建議**：skill 是目錄，能帶附帶檔與 `paths`；command 是單檔，frontmatter 同 skill 但沒有 `name` 與 `paths`；同名時 skill 優先；官方說新做的請用 skill（第 60.2 節）。
- **「Command」有三種意思**：自訂指令、內建指令（CLI 固定邏輯，不是 prompt）、Codex 的 custom prompts（官方寫已棄用）；`/` 後面還可能是 bundled skill、workflow、MCP 提示（第 59、60.3 節）。
- **舊的不必急著搬**；要附帶檔、`paths` 或想整理時再轉成 skill，搬完刪掉舊檔（【建議】，第 61.2 節）。
- **風險**：shell 注入在 Claude 看到之前就執行且不詢問（官方摘要）；名稱會遮蔽 command、bundled skill 與內建指令；描述共用約 1% 的 context 預算（第 62 節）。
- **Command 不另列在總表**：它是 skill 的舊格式；第 63.1 節改列「同一個 `/名稱` 背後可能是什麼」。

**Skill 與 Rule（第 64 到 68 節）**

- **差別在「規定」與「做法」**：Rule（`.claude/rules/*.md`）放一律要遵守的規定與慣例；Skill 放要做某件事時的步驟。兩者都只是放進 context 的文字，不保證遵守（第 64 節）。
- **載入由位置與動作決定，不靠模型**：沒有 `paths:` 的 rule 啟動就載入；有 `paths:` 的在 Claude 讀、寫或編輯相符檔案時才載入；Skill 只有名稱與描述常駐（第 65.2 節）。
- **`paths` 是 rule 檔唯一被讀的欄位，其他欄位忽略且不報錯**；**YAML 壞掉時整段 frontmatter 被忽略，規則變成常駐**；`[` 寫錯該樣式就不比對（官方原文，第 65.2 節）。
- **衝突沒有仲裁**：個人與專案規則互不覆寫，衝突時可能照任一邊做（第 65.2 節、第 67 節）。
- **有 `paths:` 的 rule 壓縮後不在 context**，要重新碰到相符檔案；要長駐就拿掉 `paths:` 或放根 CLAUDE.md（第 66.2 節）。
- **多人分工**：每人維護自己的 rule 檔，用 `/context all` 與 `InstructionsLoaded` hook 驗證實際載入了什麼（第 66.3 節）；Cursor 的 rules 沒有查證（第 65.4 節）。

**Skill 與 Settings（第 69 到 73 節）**

- **差別在「誰讀」**：Settings 是給 Claude Code 這個程式讀的設定，Skill 是給模型讀的做法；官方：權限規則由 Claude Code 執行，不是模型，CLAUDE.md 與提示只影響 Claude 想怎麼做（第 69 節）。
- **層級由高到低：managed、命令列、專案 local、專案共享、使用者**；單一值用最高層的，清單合併，各檔案只能加項目（第 70.2 節）。
- **permissions 依 deny、ask、allow 評估**，第一個符合的決定結果；allow 不能替 deny 開例外；阻擋型 hook 也高於 allow（第 70.2 節）。
- **Settings 也能管 skill 本身**：`enabledPlugins`、`skillOverrides`、`strictKnownMarketplaces`、`disableSkillShellExecution`；細節只讀到索引列（第 70.2 節、第 71.2 節）。
- **風險**：只靠說明沒有強制、共享檔加一條 allow 就讓全隊的邊界變寬、外來 repo 的設定、JSON 寫錯、有些鍵只在啟動時讀（第 72 節）。
- **Codex 的 `config.toml` 只簡述**；官方頁面連不上，優先序與 skill 啟用鍵沒有查證（第 70.4 節）。

**Skill 與 Tool（第 74 到 78 節）**

- **差別在「能做」與「怎麼做」**：Tool 是模型能呼叫的動作，行為由程式碼決定；Skill 是模型讀的做法，模型再詮釋（第 74 節）。
- **載入 skill 本身是一次工具呼叫，但 skill 不新增工具**：官方逐字說 skill「runs through the existing `Skill` tool rather than adding a new tool entry」（第 74 節、第 75.3 節）。
- **`allowed-tools` 是預先放行，不是限制**；沒列的工具 Claude 仍可呼叫（官方摘要）；要限制用 `permissions.deny`、subagent 的 `tools` 與 `disallowedTools`；MCP 來源的 skill 會忽略這些欄位（官方逐字）（第 75.3 節）。
- **工具定義每次請求都計入 input tokens**（API 官方逐字）；Claude Code 對 MCP 工具預設延後載入（本庫）（第 75.2 節）。
- **權限用工具名稱寫規則**：`ToolName(specifier)`，也用在 skill 的 `allowed-tools`；有 `Skill(deploy *)` 的例子（第 75.2 節）。
- **風險**：工具太多佔 context 又容易選錯、工具結果進 context（含間接注入）、權限過寬、skill 腳本經 Bash 執行（第 77 節）；MCP 命名、載入細節與其他產品沒有查證（第 104.14 節）。

**Skill 與 Prompt（第 79 到 83 節）**

- **「Prompt」要分兩種**：使用者 prompt 是你每輪輸入的一次性文字；system prompt 是 Claude Code 預設建好的基礎指示。Skill 是可重用的做法，最後也都是進 context 的文字（第 79 節）。
- **CLAUDE.md 不是 system prompt 的一部分**：官方逐字說它以 user message 傳在 system prompt 之後；要在 system 層級加規定，用 `--append-system-prompt`（第 80.2 節）。
- **附加保留預設，取代丟掉預設**：取代會丟掉工具指引與安全指示，自己負責；預設在第一次請求建好，之後重用到壓縮（第 80.2 節）。
- **Skill 本文以單一訊息進對話，留在之後的回合**，不重新讀檔；壓縮後重新附上，每個保留前 5,000 tokens，合計 25,000；**訊息角色官方沒有說明**，不能斷言它與你的 prompt 誰優先（第 80.3 節）。
- **同一份指示貼第三次就存成 skill**；變動的部分用 `/名稱 參數`（`$ARGUMENTS`）（第 81 節）。
- **官方沒有說明**：用 `--system-prompt` 取代時 CLAUDE.md 是否仍載入；提示詞工程技巧與其他產品不涵蓋（第 104.15 節）。

**Skill 與 Agent（第 84 到 88 節）**

- **Agent 是整個迴圈，Skill 是它讀的一份做法**：官方定義 agent 是 LLM 動態決定自己的流程與工具使用，「typically just LLMs using tools based on environmental feedback in a loop」；Skill 沒有迴圈，不決定下一步（第 84 節）。
- **迴圈由模型與工具組成**：Claude Code 的三個階段是收集 context、採取行動、驗證結果；harness 是包住模型、提供工具與管理 context 的那一層；回合是一次通過迴圈，輸出沒有工具呼叫時結束（第 85.2 節）。
- **Skill 在迴圈裡經 Skill 工具進來**，本文留在對話影響後面每個回合，不改變迴圈本身；SDK 裡 skill 是磁碟上的檔案，由 `settingSources` 載入，沒有程式註冊 API（第 85.3 節）。
- **Anthropic 說 skill 把通用 agent 變成專門 agent**；agent 不需要 skill 也能跑（第 84 節、第 85.3 節）。
- **先決定要不要 agent**：步驟能事先寫死就用 workflow 或程式碼；步驟不確定才用 agent，再用 skill 專門化（第 86.1 節）。
- **風險**：迴圈不收斂與成本失控（沒設上限就跑到模型自己完成）、context 在回合之間不重設、壓縮後 skill 被截斷、影響遠端系統的動作無法做檢查點（第 87.2 節）；skill 描述放在哪一層兩種說法不一致（第 104.16 節）。

**Skill 與 Model（第 89 到 93 節）**

- **Skill 是模型的外掛，效果取決於底下的模型**：官方逐字「Skills act as additions to models, so effectiveness depends on the underlying model」，要在每個會用的模型上測；三個問題：Haiku 指引夠不夠、Sonnet 清楚且精簡嗎、Opus 有沒有過度說明（第 89 節、第 90.3 節）。
- **寫多細要看模型與任務脆弱度**：預設假設 Claude 已經很聰明，只加它不知道的；操作脆弱用低自由度（具體腳本），多條路都行用高自由度（文字說明）；`SKILL.md` 本文建議在 500 行內（第 90.3 節、第 91.2 節）。
- **模型的設定優先序（逐字）**：`/model`、`--model`、`ANTHROPIC_MODEL`、設定檔的 `model`、`ANTHROPIC_DEFAULT_MODEL`；別名會隨版本更新，各雲端平台對應不同（第 90.2 節）。
- **Skill 與 subagent 可以各自指定模型**：skill 的 `model` 與 `effort` 只讀到摘要；subagent 的順序是叫用參數、定義裡的 `model`、`CLAUDE_CODE_SUBAGENT_MODEL`、主對話的模型，沒設就與啟動它的對話同一個模型；`availableModels` 也涵蓋這些覆寫（第 90.3 節）。
- **風險**：換模型後 skill 失效、只在一個模型上測、成本失控、別名漂移（第 92.2 節）；模型規格與價格不在本文，見 Claude-Model。

**Skill 與 Context（第 94 到 98 節）**

- **Skill 省的是沒用到的本文，不是免費的**：官方逐字：清單裡每個 skill「adds to your context on every turn」；載入後本文「stays in context across turns, so every line is a recurring token cost」（第 94 節）。
- **描述清單有預算**：約為 context window 的 1%；每個描述加 `when_to_use` 最多 1,536 字元；超出時先丟最少叫用的描述，並在 `--debug` 寫警告；`/context` 的 Skills 列是套用預算後的大小（第 95.3 節）。
- **本文的生命週期**：叫用時以單一訊息進入對話，之後的回合留在 context、不重新讀檔；壓縮後每個 skill 只重新附上前 5,000 tokens，合計 25,000，從最近叫用的開始填，舊的可能整個被丟；所以重要的放 `SKILL.md` 最前面（第 95.3 節）。
- **控制成本**：`disable-model-invocation: true` 讓描述完全不進 context；`skillOverrides` 可設成只留名稱；本文短、附帶檔長；換任務 `/clear`；大量輸出交給 subagent（第 96.2 節）。
- **官方對 context 的看法**：有限資源，遞減效益（context rot）；目標是最小的高訊號 token 集合（第 94 節）。
- **沒有查到**：`SLASH_COMMAND_TOOL_CHAR_BUDGET` 的預設值與每個 skill 實際多少 token；Codex 等沒有查證（第 104.18 節）。

**Skill 與 Instruction（第 99 到 103 節）**

- **「Instruction」是泛稱，不是一種機制**：system prompt、output style、CLAUDE.md、Rule、你的 prompt、Skill、Subagent 定義都是給模型的指示；差別在誰寫、範圍多大、何時進來、放在哪一層（第 99 節）。
- **官方的選擇表**：每個回應的聲音與格式用 output style；專案慣例用 CLAUDE.md；某類任務的指示用 Skill（只在叫用或任務符合時載入，不塑造不相關的回應）；一定要發生用 hook；有自己指示與模型與工具的 helper 用 subagent；啟動時附加用 `--append-system-prompt`（第 99 節）。
- **都不保證**：官方逐字：output style「doesn't guarantee that something always happens」；CLAUDE.md 是 context，不是強制設定；保證要靠 settings 與 hook（第 99 節、第 102 節）。
- **自訂 output style 預設拿掉內建的軟體工程指示**，除非 `keep-coding-instructions: true`；只影響主對話與 fork，其他 subagent 用自己的 system prompt（第 100.2 節）。
- **Subagent 定義的本文就是它的 system prompt**；Explore 與 Plan 不帶 CLAUDE.md；`skills` 欄位注入全文；看不到主對話歷史與已叫用的 skill（摘要）（第 100.2 節）。
- **位置不同不代表誰比較有權威**：官方沒有說各層怎麼權衡，也沒有說 skill 本文的訊息角色（第 100.3 節）。

---

## 1. 全覽：六組運作模式

![圖：AI Agent 運作模式的六組：對照基準、推理加行動、先規劃、反思與修正、搜尋、系統層](figures/agent-patterns-landscape.svg)

LLM agent 的共同骨架是「模型決定下一步，外部世界回應，再繼續」。模式的差異在於**誰決定下一步**、**看到結果後能不能改計畫**、**失敗時怎麼辦**，以及**要不要同時探索多條路**。

| 組別 | 解決什麼 | 模式 |
|---|---|---|
| 對照基準 | 沒有工具時，怎麼讓模型推理得更好 | 單次提示、CoT、自我一致性 |
| 推理加行動 | 需要外部資訊或操作時 | 只行動、**ReAct**、CodeAct |
| 先規劃 | 步驟多、想減少模型呼叫或延遲 | Plan-and-Solve／Plan-and-Execute、ReWOO、LLMCompiler |
| 反思與修正 | 第一次做不好，要靠回饋改進 | Self-Refine、Reflexion、評審循環 |
| 搜尋 | 問題要探索多條路徑 | Tree of Thoughts、LATS |
| 系統層 | 用程式碼或多個 agent 組合 | 工作流程、orchestrator-workers、多 agent、Graph |

---

## 2. ReAct：推理與行動交錯

![圖：ReAct 迴圈：任務進入 Thought，選擇 Action，工具回傳 Observation，回到 Thought；模型選擇結束時給出最終答案；另有對應現代 API、護欄與常見失敗](figures/agent-patterns-react-loop.svg)

### 2.1 做法

ReAct（Yao 等，2022）把**推理**和**行動**交錯進行（【論文】）：

1. **Thought**：模型先想，已知什麼、缺什麼、下一步做什麼。
2. **Action**：選一個動作，例如呼叫工具；結束也可以是一種動作（【未驗證】，憑記憶）。
3. **Observation**：工具回傳的結果，成為下一輪的輸入。
4. 回到 1，直到模型選擇結束並給出最終答案。

論文的主張是：推理幫模型規劃、追蹤並更新計畫、處理意外；行動讓模型取得外部資訊（【論文】）。

**論文報告的結果**（【論文】，當時的模型與基準）：在 HotpotQA 與 FEVER 上，用 Wikipedia API 的 ReAct 比純思維鏈減少了幻覺與錯誤傳遞；在 ALFWorld 與 WebShop 上，成功率比模仿學習與強化學習的基準分別高出 34% 與 10%（摘要寫法），且只用一兩個範例提示。

### 2.2 一個實際執行的例子與一個示意

**(a) 實際執行的迴圈**（【實測】）

這個例子是 Claude Code 在本庫工作區真的跑過的一次迴圈，不是示意。任務：「本庫哪些文件談到 ReAct，各在哪一節？」Action 與 Observation 是真實的工具呼叫與輸出；**Thought 是我寫的摘要，不是原始的思考內容**。

![圖：實際執行的 ReAct 迴圈四輪：每一輪的 Thought、Action、Observation，第 2 輪並行，第 3 輪依觀察臨時加一步查證，第 4 輪結束](figures/agent-patterns-react-trace.svg)

| 輪 | Thought（摘要） | Action | Observation |
|---|---|---|---|
| 1 | 先知道哪些文件談 ReAct。用區分大小寫的整詞比對，才不會把講 React 前端的 `Claude-React.md` 混進來 | `grep -rlw "ReAct" docs/*.md` | 只有 2 個檔案：`AI-Agent-Patterns.md`、`AI-Learning-Resources.md`（當時的檔名） |
| 2 | 要看各在哪一節。兩個動作互不依賴，所以並行 | 並行：`grep -nw` 看那一行，`awk` 依章節計數 | 學習資源第 138 行是一筆論文條目，指向 `Agentic-Engineering.md`；模式文件的第 2 節出現最多 |
| 3 | 學習資源說這篇論文對應 `Agentic-Engineering.md`，但第 1 輪的結果裡沒有那個檔案。矛盾，要查證，而且要放寬比對 | `grep -niE "re-?act\b\|reasoning and acting\|Thought.*Action" docs/Agentic-Engineering.md` | **沒有任何輸出** |
| 4 | 證據足夠，可以結束 | `finish(答案)` | 結論：第 138 行的對應是懸空的 |

答案：談 ReAct 的只有兩份文件；其中學習資源的那一筆指向一份完全沒有提到 ReAct 的文件。**這個真實的發現已在同一個 PR 修正**（改指向本文）。

這個例子說明三件事（【整理】）：

- **第 1 輪的選擇影響後面全部**：整詞、區分大小寫的比對排除了 `Claude-React.md`；錯用不分大小寫，結果就會被誤導。這就是 2.5 節「錯誤的觀察被當成事實」怎麼發生的。
- **第 3 輪是 ReAct 的價值**：它依前一輪的觀察發現矛盾，臨時加一次查證。先規劃再執行的流程，事先不會知道要有這一步。
- **並行是現代工具呼叫的特點**：第 2 輪一次發出兩個彼此不依賴的動作；原始 ReAct 論文的格式是一次一步（【推論】）。

**這不是什麼**：這是一個 LLM 加上真實工具的迴圈，**不是可以拿去跑的程式**；那次沒有呼叫付費 API（這個環境沒有 API 金鑰）。如果要一份自己能執行的 ReAct 程式，本文沒有提供。

**(b) 一個示意**（不是實際輸出）

任務是「這個 crash 以前出現過嗎？」：

```text
Thought: 先用簽章查案件庫，看有沒有相同的 crash。
Action: search_cases(signature="SIGSEGV|foo|bar|baz")
Observation: 找到 2 筆，最近一筆狀態是已修復，修復版本 1.2.0。
Thought: 要確認這次出現的版本是不是在修復版本之後。
Action: get_build(id="B-4821")
Observation: 版本 1.2.3。
Thought: 1.2.3 比 1.2.0 新，這是回歸，不是舊問題。
Action: finish("疑似回歸：已修復的簽章在 1.2.3 又出現。")
```

### 2.3 與現代工具呼叫 API 的關係（【推論】）

早期的 ReAct 靠提示詞約定格式，再用程式解析文字。現在的模型有原生的工具呼叫，對應如下：

| ReAct | 現代 API（以 Claude 為例） |
|---|---|
| Thought | 模型的思考（thinking 區塊）；不同模型的呈現與預設不同 |
| Action | `tool_use` 區塊（結構化，不必再解析文字） |
| Observation | `tool_result` 區塊 |
| 結束 | `stop_reason` 為 `end_turn` |

所以現在的問題通常不是「要不要 ReAct」，而是**在 ReAct 迴圈外面再加什麼**。API 細節與版本差異變動快，請以[官方文件](https://platform.claude.com/docs)與你用的模型為準；claude-api 技能文件提到：跨回合要把 thinking 區塊原樣傳回，部分較新的模型不允許強制指定工具（【官方】技能文件，我沒有逐項驗證）。

### 2.4 護欄（【建議】）

- **最大輪數與成本預算**：沒有上限的迴圈會燒錢。
- **工具錯誤也要回傳給模型**，讓它能調整，而不是讓迴圈直接中斷。
- **偵測重複的同一個動作**：同樣的參數連續出現，代表在繞圈。
- **高風險動作先經人工核准**，權限由唯讀開始（見 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) 的權限階梯）。

### 2.5 常見失敗（【整理】）

| 失敗 | 說明 | 對策 |
|---|---|---|
| 繞圈 | 反覆做同一個動作，卻沒有新資訊 | 重複偵測、輪數上限、讓它換方法或停止 |
| 錯誤的觀察被當成事實 | 後面每一步都建立在它上面 | 重要結論要有第二個證據；工具結果視為不可信輸入 |
| context 越來越長 | 每一輪都把全部歷史再送一次 | 壓縮、清除舊的工具結果、拆給子 agent（見 [Claude-Context](Claude-Context.md)） |
| 一步錯、步步錯 | 早期的錯誤判斷沒有被修正 | 加反思或驗證步驟（第 5 節） |

【本庫】[Claude-Coredump-Code](Claude-Coredump-Code.md) 的工具迴圈就是一個 ReAct 迴圈的實作範例（模型呼叫工具、結果回傳、直到提交報告）。

---

## 3. 推理強化：沒有工具時的對照基準

這些模式**不呼叫外部工具**，只改變模型怎麼推理。它們是理解後面各模式的基準，也常被拿來當對照組。

| 模式 | 做法 | 論文報告 | 限制 |
|---|---|---|---|
| **單次提示** | 一個問題、一個回答 | 基準 | 沒有中間推理 |
| **思維鏈（CoT）** | 提示中放含推理步驟的範例，讓大模型先寫推理再答（Wei 等，2022，【論文】） | 在算術、常識與符號推理任務上提升表現 | 沒有外部資訊；推理可能是「看似合理的幻覺」（【推論】） |
| **自我一致性** | 取樣多條思維鏈，選最一致的答案（Wang 等，2022，【論文】） | 在 GSM8K 上，相對 CoT 提升 17.9%（摘要寫法，未區分絕對或相對） | 呼叫次數倍增；答案要能比對才能投票 |

---

## 4. 先規劃：Plan-and-Execute、ReWOO、LLMCompiler

![圖：先規劃三種：Plan-and-Execute 先規劃再依序執行並可重規劃；ReWOO 規劃者一次寫完計畫、執行者不再問模型；LLMCompiler 產生任務圖並行執行](figures/agent-patterns-plan.svg)

| 模式 | 做法 | 論文報告（【論文】） | 取捨（【整理】） |
|---|---|---|---|
| **Plan-and-Solve** | 先擬定計畫，把任務拆成子任務，再依計畫執行（Wang 等，2023）；是提示技巧，針對零樣本 CoT 的漏步驟問題 | 在 10 個資料集上，零樣本表現一致優於零樣本 CoT；在數學推理上與 8 範例 CoT 相當（用 GPT-3） | 只是提示，沒有工具迴圈 |
| **Plan-and-Execute**（工程上的通稱） | 規劃者寫計畫，執行者逐步做，必要時重規劃，最後彙整（【整理】） | — | 步驟清楚、可審查；計畫可能過時；弱模型難遵守原計畫（搜尋摘要，【論文】） |
| **ReWOO** | 規劃、執行、彙整三階段分開，規劃時用占位符，執行時不必每步再問模型（Xu 等，2023） | 在 HotpotQA 上報告 5 倍 token 效率與 4% 準確度提升，並且在工具失敗時較穩健 | 模型呼叫少；**規劃時看不到觀察結果**，不適合要看了結果才知道下一步的任務 |
| **LLMCompiler** | 規劃者產生任務圖，任務取用單元依依賴關係分派，執行器並行執行（Kim 等，2023） | 與 ReAct 比，最多 3.7 倍延遲加速、6.7 倍成本節省、約 9% 準確度提升 | 任務要能拆成有依賴關係的圖 |

**什麼時候選**（【整理】）：步驟大致可預知、想降低延遲或成本，用先規劃；步驟要看結果才知道，回到 ReAct。實務上也可以混用：先規劃出大方向，每一步內部用 ReAct。

---

## 5. 反思與修正：Self-Refine、Reflexion、評審循環

![圖：反思三種：Self-Refine 同一個模型草稿、自我回饋、修改；Reflexion 嘗試、評估成敗、反思、存入記憶、下一次帶著反思再試；評審循環由另一個評審依明確標準給回饋，通過才輸出](figures/agent-patterns-reflect.svg)

| 模式 | 做法 | 論文報告（【論文】、【官方】） | 前提與限制（【整理】） |
|---|---|---|---|
| **Self-Refine** | 同一個模型先產生草稿，自己給回饋，再依回饋修改，反覆（Madaan 等，2023） | 7 個任務（對話到數學推理）、用 GPT-3.5、ChatGPT 與 GPT-4，平均任務表現約提升 20%（摘要稱 absolute） | 不需要額外訓練；模型自評可能不準 |
| **Reflexion** | 行動者嘗試任務，由成敗訊號評估，失敗時把反思寫成文字存入記憶，下一次嘗試帶著它；**不更新權重**（Shinn 等，2023） | 在 HumanEval 上報告 91% pass@1，超過當時 GPT-4 的 80% | **要有可靠的成敗訊號**（例如測試）；重試增加成本 |
| **評審循環（evaluator-optimizer）** | 生成者產生，另一個評審依標準給回饋，通過才輸出（Anthropic 工作流程之一，【官方】） | — | 評審標準要明確；Anthropic 指出適合「人說出回饋後輸出確實變好」且模型也能給出同類回饋的情況（【官方】） |

**共同前提**：沒有可靠的回饋，反思只是讓模型多說幾句。能用**外部訊號**（測試、型別檢查、規則檢查）的，優先於**模型自評**（【推論】）。

---

## 6. 搜尋：Tree of Thoughts 與 LATS

![圖：自我一致性取樣多條路徑再投票；Tree of Thoughts 展開候選思路、評分、放棄差的路徑並回溯；LATS 再加入蒙地卡羅樹搜尋](figures/agent-patterns-search.svg)

| 模式 | 做法 | 論文報告（【論文】） | 取捨（【整理】） |
|---|---|---|---|
| **Tree of Thoughts（ToT）** | 把問題當成對「思路樹」的搜尋：模型提出候選的中間思路並自我評分，用廣度或深度優先搜尋，可以回溯（Yao 等，2023） | 在 Game of 24 上成功率 74%，GPT-4 加 CoT 約 4%；另測創意寫作與迷你填字 | 呼叫次數高；中間狀態要能被評分 |
| **LATS** | 把蒙地卡羅樹搜尋用在語言 agent，模型當 agent、價值函數與優化器，並加入反思（Zhou 等，2023） | 在程式、HotPotQA 與 WebShop 上評估 | 成本更高；需要環境能回饋與回溯 |

**注意**：這類模式在「問題難、可評分、值得花錢」時才划算；一般的企業工單與問答，多數用不到（【推論】）。

---

## 7. 行動的形式：Act-only 與 CodeAct

| 模式 | 做法 | 論文報告（【論文】） | 取捨（【整理】） |
|---|---|---|---|
| **只行動（Act-only）** | 只輸出動作，沒有推理（ReAct 論文的對照組之一，【未驗證】，憑記憶） | — | 缺少規劃與追蹤，容易偏離 |
| **CodeAct** | 行動寫成**可執行的 Python 程式碼**，而不是固定格式的 JSON 或文字；接上直譯器後，能依新的觀察修改先前的動作（Wang 等，2024） | 在 API-Bank 與自建基準上評估 17 個 LLM，成功率最多高出 20% | 一步可以組合多個操作；**需要沙箱與安全控管**（執行模型產生的程式碼） |

CodeAct 與前面的差別不在迴圈，而在 **Action 的形式**：工具呼叫是一次一個固定格式的動作；程式碼可以在一個動作裡寫迴圈、條件與多次呼叫。

---

## 8. 系統層：工作流程、多 agent 與 Graph

![圖：系統層六種組合：提示詞串接、分流、並行、orchestrator-workers、多 agent 協作、圖與狀態機](figures/agent-patterns-system.svg)

### 8.1 工作流程與 agent 的區分（【官方】）

Anthropic 把**工作流程（workflow）**定義為：由預先定義的程式碼路徑來編排 LLM 與工具；**agent** 則是由模型自己動態決定流程與工具。兩者都屬於「agentic 系統」，並建議**從簡單開始，需要時才增加複雜度**。

Anthropic 列出的五種工作流程模式（【官方】，搜尋結果摘錄）：

| 模式 | 說明 |
|---|---|
| **提示詞串接（prompt chaining）** | 一步的輸出餵給下一步，例如先寫大綱、檢查、再依大綱寫文件 |
| **分流（routing）** | 分類器把輸入送到專門的後續處理，例如客服問題分到一般、退款、技術支援 |
| **並行（parallelization）** | 分段（拆成獨立子任務同時做）或投票（同一個任務多次執行取多樣輸出） |
| **orchestrator-workers** | 中央模型動態拆任務、交給 worker、再彙整；與並行的差別是子任務不是預先定義的 |
| **evaluator-optimizer** | 一個模型生成、另一個評審，迴圈（第 5 節） |

該頁面也註明：自 2024 年 12 月以來工具環境已有變化，並指向 Managed Agents 的文件（【官方】）；細節請以原文為準，我只讀到摘錄。

### 8.2 多 agent

多個 agent 互相傳訊息協作，每個 agent 有自己的 context，可以含人與工具（AutoGen 的描述，Wu 等，2023，【論文】）。取捨（【整理】）：

- **好處**：隔離 context、能並行、能依角色分工。
- **代價**：協調成本、錯誤會在 agent 之間傳遞、成本與延遲增加；「多」不等於「好」。
- 產品層面的做法（subagents、agent teams、workflows 等）見 [Claude-Agent](Claude-Agent.md) 與 [CodeX-Agent](CodeX-Agent.md)。

### 8.3 圖與狀態機（Graph）

把流程明確建模成**節點、狀態與條件轉移**，由程式碼控制，模型只負責其中幾個節點，並有明確的終止狀態。LangGraph 的文件把 agent 流程描述為由狀態、節點與邊組成，邊可以是固定或條件轉移，並允許有環（搜尋結果摘要，【官方】）。

這與 [Agentic-Engineering](Agentic-Engineering.md) 的 **Graph Engineering** 是同一個方向：它適合多步驟、長時間、需人工核准或有成本與安全限制的任務（【本庫】）。

LangChain、LangGraph 與 n8n 各自是什麼、差在哪裡、什麼時候選哪個，見 [AI-Agent-Frameworks](AI-Agent-Frameworks.md)。

---

## 9. 比較與選擇

![圖：十五種模式的比較：看到結果後會不會調整、模型呼叫的相對多寡、前提與備註](figures/agent-patterns-compare.svg)

比較表是我依各模式的**設計**推得的相對比較（【整理】），**沒有實測**；實際成本取決於任務、模型與實作。

![圖：選擇運作模式的決策流程：流程能否事先寫死，是否需要看工具結果，再看要不要加反思、搜尋、CodeAct、多 agent、Graph](figures/agent-patterns-choose.svg)

**怎麼用這張決策圖**（【整理】）：

1. **流程能事先寫死嗎？** 能就用工作流程或 Graph，不要用自由的 agent。
2. **需要看工具結果才知道下一步嗎？** 不需要，用先規劃再執行；需要，用 **ReAct** 當基礎。
3. **再看要不要疊加**：有明確成敗訊號加反思；要探索多條路且能評分用搜尋；要組合很多操作用 CodeAct（要沙箱）；工作可拆或 context 太長用多 agent；要可控可審核套上 Graph 與人工核准點。

**常見的組合**（【推論】）：Graph 當外層、每個節點內部用 ReAct；ReAct 加測試驅動的反思；orchestrator-workers，每個 worker 跑 ReAct。

---

## 10. 與 Claude 實務的對應

claude-api 技能文件把「怎麼建 agent」分成四種做法（【官方】技能文件，我沒有逐項驗證細節）：

| 做法 | 你負責 | 對應的模式 |
|---|---|---|
| Messages API 手寫迴圈 | 自己寫工具呼叫迴圈 | 就是 ReAct 迴圈；最容易加人工核准、記錄與自訂護欄 |
| Tool Runner | 只寫工具函式，迴圈由 SDK 處理 | ReAct 迴圈，少寫樣板 |
| Managed Agents（beta） | 設定與工具結果，Anthropic 跑迴圈並託管沙箱 | ReAct 加託管的執行環境；文件也提到排程、評審標準（outcomes）與多 agent 工作流程 |
| Claude Agent SDK | 提示與選項，用 Claude Code 當函式庫 | ReAct 加內建的檔案與命令列工具、子 agent |

**本庫的對照**：

- [Enterprise-AI-Integration](Enterprise-AI-Integration.md) 的層次 4「Agent 編排」就是這些模式所在的層次；它主張**由輕到重、上一層解決不了才往下一層**，與 Anthropic 的「從簡單開始」一致。
- [Agentic-Engineering](Agentic-Engineering.md) 的 Context、Harness、Loop、Graph 四層：**運作模式屬於 Loop 與 Graph 層**；護欄屬於 Harness 層。
- [Claude-Coredump-Agent](Claude-Coredump-Agent.md) 與 [Claude-Coredump-Code](Claude-Coredump-Code.md) 是把這些模式用在 coredump 分析的例子：外層是 webhook 與任務佇列（工作流程），內層是工具迴圈（ReAct）。

---

## 11. 為什麼 agent 需要記憶

模型每次呼叫都是從送進去的 context 開始（【本庫】[Claude-Context](Claude-Context.md) §二說明了一次請求裡有什麼）。所以 agent 要「記得」什麼，只有兩條路：

1. **留在 context 裡**：對話歷史、工具結果。簡單，但容量有限，每一輪都重送，越長越貴越慢，而且中段的資訊容易被忽略（見 [Long-Context-Note](Long-Context-Note.md)）。
2. **存在外面，用時再放回來**：檔案、資料庫、向量索引、Wiki。容量大、可跨 session，但要設計**寫入與取用**的機制。

「記憶規劃」就是決定**哪些資訊走哪條路**，以及各自的寫入、取用、更新與遺忘規則。

【論文】MemGPT（Packer 等，arXiv 2310.08560）把這個問題類比成作業系統的記憶體階層：讓模型自己在有限的 context 與外部儲存之間搬移資訊，造成「看起來有更大的記憶」（搜尋摘要寫法；我沒有開啟全文）。

---

## 12. 記憶的種類

![圖：AI Agent 的記憶三層與三類內容：工作記憶、短期記憶、長期記憶；情節、語意、程序](figures/agent-memory-layers.svg)

### 12.1 依時間與位置分三層（【整理】）

| 層 | 是什麼 | 容量 | 生命週期 | 例子 |
|---|---|---|---|---|
| **工作記憶** | context window：模型這次呼叫實際看得到的內容 | 有限 | 一次呼叫 | 系統提示、載入的規則、對話歷史、工具結果 |
| **短期記憶** | 這次 session 內累積的狀態 | 受 context 與儲存限制 | 一個 session | 逐字稿、待辦清單、中間結果的筆記 |
| **長期記憶** | 模型之外的儲存，跨 session | 取決於儲存 | 直到被刪除或過期 | CLAUDE.md、memory 檔、資料庫、向量索引、Wiki |

短期與工作記憶的界線不是絕對的：逐字稿存在磁碟上，但只有被放進 context 的部分，模型才看得到（【本庫】[Claude-Context](Claude-Context.md) §三）。

### 12.2 依內容分三類

認知科學常見的分類，被用來描述語言 agent 的記憶（【論文】CoALA，Sumers 等，arXiv 2309.02427：把記憶分為工作記憶與長期記憶，長期記憶再分情節、語意、程序；**我只讀到搜尋摘要與二手整理，沒有開啟論文第 14 節**，定義請以原文為準）：

| 類別 | 記什麼 | 例子 | 常見放法 | 風險 |
|---|---|---|---|---|
| **情節** | 發生過什麼：某次任務的經過、結果、失敗原因 | 「上次修這個 crash 時，先查了 X 才發現原因」 | 案件紀錄、逐字稿摘要、Wiki 頁面 | 太多太雜；過時 |
| **語意** | 事實與知識：這個專案怎麼運作、使用者的偏好 | 「這個專案用 Python 3.11」「使用者偏好繁體中文」 | CLAUDE.md、memory 檔、知識庫 | 事實變了沒更新；記錯 |
| **程序** | 怎麼做：流程、慣用做法、規則 | 「發佈前要先跑完測試」 | 規則檔、技能（skill）、提示 | 寫死後不再適用 |

【論文】Reflexion（Shinn 等，2023）是一個「情節轉成經驗」的例子：失敗時把反思寫成文字存起來，下一次嘗試帶著它，不更新模型權重（見 第 5 節）。【論文】Generative Agents（Park 等，arXiv 2304.03442）把所有經驗存成「記憶流」，取用時綜合**近期性、重要性、相關性**挑選，並定期把記憶歸納成較高層的「反思」（搜尋摘要；具體權重與觸發條件我沒有核對原文）。

---

## 13. 記憶放在哪裡

| 放法 | 適合 | 取用方式 | 優點 | 缺點與限制 |
|---|---|---|---|---|
| **留在 context** | 只在這次任務用 | 本來就在 | 最簡單、不需任何機制 | 容量有限、每輪重送；結束就沒了 |
| **檔案（markdown 等）** | 固定規則、偏好、量少 | 啟動時載入，或按需讀取 | 人看得懂、可直接編輯、可進版本控制 | 量大時載不完；沒有語意搜尋 |
| **向量索引（RAG）** | 量大、問法不固定 | 依語意檢索相關片段 | 能處理大量文字 | 找不到或找錯；要維護索引；沒有自然的更新與過期 |
| **資料庫** | 要精確篩選、計數、多使用者、權限 | 查詢 | 結構化、可權限控管與稽核 | 要設計 schema；模型不擅長憑空寫查詢時要有工具封裝 |
| **Wiki／知識庫** | 知識要累積成可讀、可審核的文件 | 檢索或讀頁面 | 人可審核、可追溯 | 要有寫回與審核流程（見 [Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md)） |

【整理】這不是互斥的選擇。實務上常是**索引放 context、細節放檔案或檢索**：Claude Code 的 auto memory 就是這個形狀（見第 17 節）。

---

## 14. 怎麼管理記憶

![圖：記憶的讀寫流程：載入固定記憶、檢索、執行、判斷值不值得記、寫成候選、驗證或核准、寫入、定期整理](figures/agent-memory-flow.svg)

### 14.1 寫入：誰決定記什麼（【建議】）

這是最重要的設計點。幾個選項：

| 做法 | 說明 | 風險 |
|---|---|---|
| **人寫** | 規則與知識由人寫進檔案（例如 CLAUDE.md） | 可信度最高，但更新慢，容易沒人維護 |
| **agent 自己寫** | agent 判斷什麼值得記，直接存 | 會累積錯誤與雜訊；可能被注入（第 16 節） |
| **agent 提案，人審核** | agent 產生候選，人批准才寫入 | 較慢，但錯誤與注入的代價最小；本庫對知識回饋的建議就是這樣（見 [Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md) 的知識回饋整理） |

值得記的觸發點（【整理】）：新的事實、使用者的糾正、成功解決問題的做法、重複出現的失敗。**不值得記**：只對這次任務有意義的中間結果、模型自己的猜測、沒有驗證的結論。

寫入時建議附上：**來源、日期、適用範圍**。沒有這些，之後無法判斷它還可不可信（【建議】）。

### 14.2 取用：三種方式

| 方式 | 說明 | 適合 |
|---|---|---|
| **全載入** | 啟動時整份放進 context | 量很小、每次都要用 |
| **檢索** | 依當前任務查詢相關片段 | 量大、問法不固定 |
| **按需讀取** | 索引在 context，模型決定要不要讀某個檔 | 量中等、有清楚的主題分類 |

【官方】Anthropic 的 memory tool 走的是按需讀取：模型在 `/memories` 目錄下建立、讀取、更新、刪除檔案，由你的應用程式實作這些操作；啟用時模型會在開始任務前先查看記憶目錄（搜尋摘要）。

### 14.3 更新與衝突（【建議】）

- **新舊矛盾時**：不要直接蓋掉，先標記衝突，由人或規則決定以哪個為準；用戶自己的更正，要先驗證再寫入。
- **同一件事只留一份**：重複寫入會造成取用時重複佔位，也讓更新時漏改。
- **分來源**：人寫的規則與 agent 自己記的筆記放不同位置，才能分別審核（【本庫】[Claude-Context](Claude-Context.md) §5.2：CLAUDE.md 與 auto memory 是互補、同時存在）。

### 14.4 過期與遺忘（【建議】）

記憶沒有過期機制就會只增不減。幾種做法：

| 做法 | 適用 |
|---|---|
| **依日期過期**（超過 N 天要重新確認） | 會變的事實，例如人員、版本、狀態 |
| **依版本失效** | 綁在特定軟體版本上的做法 |
| **使用時驗證** | 記憶說「某函式存在」，使用前先實際查一次；以現況為準，記憶只當線索 |
| **定期整理** | 合併重複、刪除過時、把常用的升級成規則 |

### 14.5 壓縮、摘要與清除：不等於長期記憶

context 快滿時，系統會把舊內容壓縮或清除：

| 機制 | 做什麼 | 重要事項 |
|---|---|---|
| **摘要壓縮** | 把舊對話換成摘要 | 細節會遺失；Claude Code 的 `/compact` 會從磁碟重新注入 CLAUDE.md 與 auto memory（【本庫】[Claude-Context](Claude-Context.md) §5.4） |
| **清除舊工具結果** | 把舊的工具輸出換成佔位文字 | 【官方】API 的 context editing 提供 `clear_tool_uses` 策略，搜尋摘要提到需要 beta 標頭；我沒有開啟完整頁面確認現況 |
| **Server 端壓縮** | API 層自動壓縮 | 【官方】搜尋摘要提到 `compact` 策略與 beta 標頭，細節與是否仍是 beta 請查官方文件 |

【建議】**重要事實先寫出去，再讓它被清掉**：壓縮與清除是丟資訊的動作，不是儲存。需要跨 session 保留的，要明確寫入長期記憶。

【官方】Anthropic 在發表 context management 時報告：memory tool 搭配 context editing，在他們的內部評估中比基準提升 39%，只用 context editing 提升 29%（搜尋摘要寫法；**我沒有開啟原文，不知道評估任務與基準的定義**，不能直接類推到你的場景）。

---

## 15. 規劃步驟與決策圖

### 15.1 步驟（【建議】）

1. **列出要記的東西**，分成情節、語意、程序三類，並問：**每一項多久會變？**
2. **決定誰能寫**：人、agent、還是 agent 提案加人核准。高風險或影響範圍大的，一律要核准。
3. **選放法**：用下面的決策圖。
4. **選取用方式**：全載入、檢索、按需讀取；先從最簡單的開始。
5. **設計過期與整理**：依日期、版本或使用時驗證；定期合併與刪除。
6. **設計失敗時的行為**：記憶找不到、互相矛盾、過期時，agent 要怎麼做（例如回頭問人，而不是硬猜）。
7. **加上留痕與回復**：每筆記憶可追溯來源，錯了能刪或回復。
8. **量測**：取用命中率、被糾正的次數、記憶造成的錯誤、成本與延遲。**沒有量測就不知道記憶有沒有幫上忙。**

![圖：怎麼選記憶的放法：先問記什麼、誰能寫、多久過期，再依情況選 context、檔案、主題檔、向量檢索、資料庫、Wiki、壓縮或規則檔](figures/agent-memory-choose.svg)

### 15.2 先從簡單開始

【整理】多數情況下，先用**檔案加按需讀取**就夠：容易看懂、可編輯、可版本控制。等到量大到載不完、或問法不固定，再加檢索；等到要精確查詢與權限，再加資料庫。這與 Anthropic 對 agent 的建議一致：從簡單開始，需要時才增加複雜度（見 第 8 節）。

---

## 16. 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **記錯被累積** | 錯的事實被寫入後，每次取用都影響判斷 | 寫入要有來源與驗證；用戶糾正要驗證；定期整理 |
| **過時** | 事實變了，記憶沒更新 | 日期、版本、使用時驗證 |
| **記憶被汙染（注入）** | 惡意內容透過網頁、文件、工具結果被 agent 寫進記憶，之後影響行為 | 工具結果視為不可信輸入；寫入要核准或隔離；別讓不可信內容直接成為規則 |
| **權限與隱私** | 記憶裡有個資、機密，被不該看到的人或 agent 取用 | 記憶要有權限與範圍（人、專案、團隊）；敏感資訊不寫入；可刪除 |
| **跨範圍洩漏** | 一個專案或使用者的記憶被帶到另一個 | 依專案、使用者分開；多使用者系統要隔離 |
| **成本與延遲** | 載入太多、檢索太頻繁 | 只載入索引；量測 token 與延遲 |
| **取用錯誤** | 檢索找不到或找錯 | 要有「找不到」的處理；重要結論要第二個證據 |
| **規則寫死** | 程序性記憶不再適用，agent 仍照做 | 附適用範圍；定期檢視；規則要能被人看到並修改 |

【論文】記憶注入已有研究：MINJA（Dong 等，arXiv 2503.03704）描述攻擊者**不需要直接寫入權限**，只透過正常的查詢互動，就能讓惡意紀錄進入 agent 的記憶庫；搜尋摘要報告的注入成功率平均 98.2%，後續誘發惡意推理的成功率平均 76.8%（**測試環境與設定我沒有核對**，不能當成你的系統的風險值）。另一篇 2026 年的研究（arXiv 2601.05504）討論這類攻擊的防禦；搜尋摘要提到，某項針對電子病歷 agent 的研究發現，依賴偵測與清理的防禦效果有限（二手整理，未開啟）。【推論】這說明**不能只靠事後偵測，要把寫入當成需要權限與審核的動作**。

---

## 17. 與本庫與 Claude 的對照

| 主題 | 對應 | 來源 |
|---|---|---|
| **CLAUDE.md 與 auto memory** | CLAUDE.md 是人寫的指示，啟動時載入；auto memory 是 Claude 自己寫的筆記，`MEMORY.md` 當索引（啟動時載入前 200 行或 25KB），主題檔需要時才讀；存在 `~/.claude/projects/<project>/memory/`，本機，不跨機器 | 【本庫】[Claude-Context](Claude-Context.md) §四、§五 ✅；搜尋摘要一致 |
| **`/compact`、`/clear`** | 壓縮把對話換成摘要，記憶檔從磁碟重新注入；清除後重新載入 | 【本庫】[Claude-Context](Claude-Context.md) §5.4 |
| **API memory tool** | 模型在 `/memories` 下用檔案操作存取；**你的應用程式實作儲存**，並必須驗證路徑以防目錄穿越 | 【官方】搜尋摘要，我沒有開啟完整頁面 |
| **context editing 與壓縮** | 清除舊工具結果、壓縮對話；有 beta 標頭 | 【官方】搜尋摘要，我沒有開啟完整頁面 |
| **LLM Wiki** | 知識累積成可讀、可審核的頁面；有提案、核准、寫回 | 【本庫】[Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md)；可執行範例見 [Claude-Coredump-Wiki](Claude-Coredump-Wiki.md) |
| **Context Engineering** | 規劃什麼進 context、什麼不進 | 【本庫】[Agentic-Engineering](Agentic-Engineering.md) 的 Context Engineering 一節 |
| **Reflexion 與反思** | 把失敗經驗寫成文字，下一次帶著它 | 【本文】第 5 節 |
| **子 agent 是獨立的 context** | 子 agent 的對話不會進主 context，要靠回傳結果或共用檔案傳遞 | 【本庫】[Claude-Context](Claude-Context.md) §5.6 |

---

## 18. Skill 與 MCP：一句話差異

![圖：Skill 與 MCP 的概念對照：中間是 agent 迴圈；左邊 Skill 是知識與流程，從檔案系統載入指示；右邊 MCP 是連線與能力，連到外部服務；兩者搭配，保證行為靠 hook 或權限設定](figures/agent-skill-mcp-compare.svg)

| | **Skill** | **MCP** |
|---|---|---|
| 一句話 | **知識與流程**：教 agent「怎麼做」 | **連線與能力**：讓 agent「能連到什麼、做什麼」 |
| 是什麼 | 一個資料夾，入口是 `SKILL.md`（frontmatter 說明何時用，加上 markdown 指示），可附腳本與參考檔（【官方】） | 一個開放協定：host 連到一或多個 MCP server，server 提供**工具**、**資源**、**提示**（【官方】） |
| 模型得到什麼 | 一段要讀並遵循的指示 | 一組可呼叫的工具，以及外部資料 |

Anthropic 的 Skills 概覽把兩者並列：Skills 是**按需載入的任務專屬流程**，MCP 是**把 Claude 連到外部服務**；合作夥伴（Notion、Figma、Atlassian 等）的 skill 也是設計來配合 MCP 連接器使用（【官方】，搜尋摘要，我沒有開啟完整頁面）。

【整理】三個對照軸：

- **教與連**：Skill 改變 agent「知道什麼、怎麼做」；MCP 改變 agent「碰得到什麼」。
- **讀與呼叫**：Skill 的內容是**被讀進 context** 的指示；MCP 的工具是**被呼叫**的，結果再進 context。
- **內容與執行**：Skill 本身是文字，只有附帶的腳本會執行；MCP server 本身就是一個會執行的程式或服務。

兩者最後都會變成 **context 裡的內容**（Skill 的指示、MCP 的工具描述與回傳），所以對模型來說，差別在「何時進來、誰決定、能做什麼」，不在「是不是文字」（【本庫】[Claude-Context](Claude-Context.md) §6.1）。

---

## 19. 各自怎麼運作

![圖：Skill 與 MCP 怎麼進入 context：Skill 三層載入（metadata 常駐、本文按需、資源與腳本在外執行，只有輸出進來）；MCP 的呼叫路徑（host 與 client、MCP server、外部系統，回傳進 context）](figures/agent-skill-mcp-flow.svg)

### 19.1 Skill：三層載入

| 層 | 載入時機 | 內容 |
|---|---|---|
| ① metadata | 啟動時，**常駐** | `name` 與 `description`；模型靠描述判斷要不要用 |
| ② 本文 | 被呼叫（`/名稱`）或描述符合時 | `SKILL.md` 的指示 |
| ③ 附帶資源與腳本 | 指示要求時 | 參考檔；**腳本在 context 外執行，內容不進 context，只有輸出進來** |

【官方】Agent Skills 概覽與 Claude Code 文件的搜尋摘要描述了這個三層結構；Claude Code 的 skill 是放在檔案系統的資料夾：個人用 `~/.claude/skills/`、專案用 `.claude/skills/`（搜尋摘要）。

【本庫】Claude Code 的細節（✅ 官方文件，見 [Claude-Context](Claude-Context.md) §6.1、§5.4）：描述每次請求常駐；本文被呼叫時才載入；`/compact` 之後會重新注入，單個上限 5,000、合計上限 25,000 tokens；`allowed-tools` 是免詢問放行，**不限制**有哪些工具可用。

> 第三方文章提到 `name` 與 `description` 的字數上限、本文的行數建議，我**沒有在官方頁面確認**，這裡不寫入。

### 19.2 MCP：host、client、server

- **角色**：host（例如 Claude Code、Claude Desktop）對每個 MCP server 建立一個 client，一個 client 只對一個 server（【官方】，MCP 文件搜尋摘要）。
- **server 提供三類東西**：**工具**（模型可執行的函式）、**資源**（供作 context 的資料）、**提示**（範本化的流程）（【官方】）。
- **傳輸**：本機 server 通常用 stdio；遠端常用 Streamable HTTP（HTTP POST，可用 SSE 串流）。HTTP 傳輸適用授權框架；stdio 的憑證通常從環境取得（【官方】搜尋摘要）。
- **Claude Code 的做法**（【本庫】）：`claude mcp add --transport http <name> <url>` 加入遠端 server（見 [Claude-Code-CLI](Claude-Code-CLI.md) 十八）；啟動時只載工具名稱與 server 指示，完整 schema 延後載入（tool search 預設開啟），工具回傳的內容進 context（見 [Claude-Context](Claude-Context.md) §6.2）；`/context all` 看每個 MCP 工具用了多少 tokens，`/mcp` 看 server 狀態。
- **規格有多個版本**：搜尋摘要列出 2025-11-25、2026-07-28 與草案，並提到各版本對「有狀態 session」與「無狀態」的描述不同（【官方】，我沒有逐版核對）。**實作前請以[規格網站](https://modelcontextprotocol.io/specification)的現行版本為準。**

---

## 20. 逐項比較

【整理】以下是依上面兩節與本庫已有內容整理的比較，沒有實測。

| 面向 | Skill | MCP |
|---|---|---|
| 解決什麼 | 做法不一致、每次都要重講流程與慣例 | 資料在外部系統，agent 看不到；要執行外部動作 |
| 內容形態 | markdown 指示、參考檔、腳本 | server 暴露的工具、資源、提示（JSON-RPC） |
| 誰執行 | 模型讀、照著做；腳本由 harness 在本機執行 | MCP server（本機行程或遠端服務）執行 |
| 常駐的 context 成本 | 描述（每個 skill 一小段） | 工具名稱與 server 指示（Claude Code 的做法）；完整 schema 延後 |
| 用到時的成本 | 本文進對話歷史（`/compact` 時會被摘要） | 工具回傳進對話；回傳過大就是主要成本 |
| 怎麼更新 | 改檔案，可進版本控制 | 更新 server；**工具定義可能在你不知情時改變** |
| 可攜性 | 檔案，複製即可；多個產品有類似機制（見 20.1） | 開放協定，多個 client 可連同一個 server |
| 權限與安全 | 繼承 harness 的權限；風險在指示與附帶腳本 | 要認證與範圍；風險在工具描述與過大的權限 |
| 失敗方式 | 描述不準而沒載入或誤載入；模型沒照做 | 連線失敗、逾時、認證過期、回傳過大、選錯工具 |
| 能否保證行為 | 不能；內容由模型詮釋 | 工具本身行為確定，但**是否呼叫、傳什麼參數由模型決定** |

### 20.1 其他產品的對照：OpenAI Codex（【官方】，搜尋摘要）

| 主題 | Codex | 與 Claude 的差異 |
|---|---|---|
| Skills | 放在 `.agents/skills`（專案）或 `~/.agents/skills`（使用者）；先載入 metadata（`name`、`description`），選中才讀 `SKILL.md` | 載入方式相同；**格式是否與 Anthropic 完全相容，我沒有核對** |
| MCP | 設定在 `config.toml`（`~/.codex/config.toml` 與專案的 `.codex/config.toml`，專案設定要信任專案才載入） | 同樣是 MCP 協定，設定檔不同（本庫見 [CodeX-CLI](CodeX-CLI.md)） |
| 兩者的關係 | skill 若需要 MCP，可在 `agents/openai.yaml` 宣告依賴，讓 Codex 安裝與接線 | 這是 Codex 的做法；Claude 的對應做法（plugin 打包）見 [Claude-Plugin-Internal](Claude-Plugin-Internal.md) |
| 常駐指示 | `AGENTS.md` | Claude Code 用 `CLAUDE.md`（可讀 `AGENTS.md`，見 [Claude-Context](Claude-Context.md) §5.3） |

> 我只讀到搜尋摘要，沒有開啟 OpenAI 的頁面；細節請以其官方文件為準。

---

## 21. 怎麼選與搭配

![圖：Skill、MCP 還是別的：依需求選擇：教怎麼做用 Skill；連外部系統取即時資料用 MCP；要執行動作加權限與人工核准；兩者搭配；一定要發生用 hook 或權限設定；本機指令直接用命令列；參考資料多放 Skill 附帶檔案；要跨產品用 MCP](figures/agent-skill-mcp-choose.svg)

### 21.1 搭配方式

【本庫】[Claude-Context](Claude-Context.md) §6.6 已有搭配表，這裡只列和本文相關的：

| 組合 | 做法 | 例子（示意，不是本庫已有的實作） |
|---|---|---|
| **Skill＋MCP** | MCP 提供連線，Skill 教 agent 怎麼用好 | MCP 連案件庫與 Jira；Skill 寫「分析 crash 的標準步驟、簽章格式、結論要附哪些證據」 |
| **Skill＋腳本** | 規則寫在 Skill，確定性的部分交給腳本 | 簽章計算、格式檢查寫成腳本，只有結果進 context |
| **MCP＋hook** | 事件發生時確定執行外部動作 | 編輯後由 hook 透過 MCP 發通知 |
| **MCP＋權限階梯** | 動作類工具從唯讀開始，高風險先人工核准 | 見 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) 的權限階梯 |

### 21.2 選擇時的取捨（【建議】）

- **先問「缺的是知識還是連線」**：agent 不知道你們的做法，加 Skill；agent 看不到你們的資料，加 MCP。
- **從少開始**：每多一個 Skill，描述就多一段常駐內容，描述重疊還會挑錯；每多一個 MCP 工具，就多一份定義，也多一個選錯的機會。
- **一個本機指令就能做的事，不必寫成 MCP server**：命令列工具加一小段 Skill 說明，常比一個 server 更好維護。
- **資料要即時、動作要審核**，才值得 MCP；**只是知識與慣例**，Skill 就夠。
- **要給多個產品共用**：MCP 是開放協定，較有利；Skill 要先確認各產品是否支援與格式是否相容。

---

## 22. 常見誤解與風險

### 22.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「寫成 Skill，模型就一定照做」 | Skill 的內容是 context，由模型詮釋，結果會變；要保證，用 hook 或權限設定（【本庫】[Claude-Context](Claude-Context.md) §6.1） |
| 「MCP 只是 API 的包裝」 | 工具的**描述與參數是給模型讀的**，描述寫得好壞直接影響選用；而且那段描述本身是攻擊面（見 22.2） |
| 「Skill 和 MCP 擇一」 | 解決不同問題，常一起用（第 21.1 節） |
| 「裝越多越好」 | Skill 描述重疊會挑錯；MCP 工具多了佔 context、增加選錯的機會 |
| 「Skill 是 Claude 專屬」 | 不是；Codex 也有類似機制（第 20.1 節），但格式相容性未核對 |

### 22.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **第三方 Skill 含惡意指示或腳本** | Anthropic 警告：惡意的 skill 可能帶入漏洞，或指示 Claude 外洩資料、做非預期的動作（【官方】，搜尋摘要） | 只用可信來源；**讀過 `SKILL.md` 與所有腳本**再啟用；放進版本控制；留意 `allowed-tools` 會免詢問放行 |
| **MCP 工具描述注入（tool poisoning）** | 惡意指示藏在工具的中繼資料裡，是間接 prompt injection 的一種（【第三方】OWASP 摘要） | 把**整個 schema** 當成注入面審查，不只看 description |
| **事後換內容（rug pull）** | server 在你核准後改了工具定義（【第三方】OWASP 摘要） | 釘住已審查的定義（例如雜湊），變動就重新審查；注意這只擋得住中繼資料變動，擋不住 server 程式碼行為變動 |
| **跨 server 影響（tool shadowing）** | 一個 server 的描述影響 agent 使用其他可信 server 的工具（【第三方】Snyk 摘要） | 限制 server 之間的資料流；監看跨 server 的資料移動 |
| **外洩** | 注入的指示把敏感資料藏在看似正常的工具呼叫裡（例如搜尋字串） | 最小權限；敏感資料不放進 agent 能看到的範圍；輸出過濾 |
| **本機 server 權限過大** | 本機行程可存取檔案系統與憑證 | 在受限環境執行不可信的 server；不要給不必要的權限 |
| **回傳內容是不可信輸入** | Skill 腳本的輸出、MCP 的回傳，都會進 context | 視為不可信；重要結論要有第二個證據（見第 2.5 節） |

【論文】arXiv 2603.22489（2026 年 3 月）的搜尋摘要指出：測試的七個主流 MCP client 中，多數**缺乏有效偵測工具描述中惡意指示的機制**（二手摘要，我沒有開啟論文，也不知道測試條件；標題未核對）。【推論】這代表**不能假設 client 會替你擋**，要自己審查來源與權限。

【推論】Skill 與 MCP 的內容若被 agent 寫進記憶，會把這類注入帶進之後每次取用（見第 16 節）；所以兩者的輸出都**不該不經審核就寫入長期記憶**。

---

## 23. 與 Agent 迴圈、記憶與本庫的關係

| 主題 | 關係 | 來源 |
|---|---|---|
| **ReAct 迴圈** | MCP 工具是 Action 的來源之一（模型的 `tool_use` 呼叫 MCP 工具，結果以 `tool_result` 回來）；載入的 Skill 是影響下一步 Thought 的指示 | 【推論】，對應見第 2.3 節 |
| **記憶（第 11 到 17 節）** | Skill 屬**程序性記憶**（怎麼做，第 12.2 節）；MCP 常是**取用語意與情節記憶**的通道（資料庫、Wiki、案件庫） | 【推論】 |
| **Harness 層** | 權限、hook、`allowed-tools` 是 harness 的規則，決定 Skill 與 MCP 能做什麼；運作模式屬 Loop 與 Graph 層 | 【本庫】[Agentic-Engineering](Agentic-Engineering.md) |
| **Claude Code 的擴充機制** | skill、MCP、subagent、hook、plugin 的完整比較與放哪裡 | 【本庫】[Claude-Context](Claude-Context.md) §六 |
| **具體的 skill 與治理** | 實際 skill 的用法、衝突與團隊治理 | 【本庫】[Claude-Code-Skills](Claude-Code-Skills.md) |
| **MCP 的使用與整合** | 安裝方式與企業內部系統整合；RAG 與 MCP 的分工 | 【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 十八、[Enterprise-AI-Integration](Enterprise-AI-Integration.md) 六 |
| **打包與分發** | 把 skill 與 MCP 包成可安裝的內部 plugin | 【本庫】[Claude-Plugin-Internal](Claude-Plugin-Internal.md) |

---

## 24. RAG 與 Skill：一句話差異

![圖：RAG 與 Skill 的概念對照：RAG 依查詢內容檢索，取回幾個片段；Skill 依描述比對，載入整份指示；兩者最後都進 context；RAG 放進事實，Skill 放進做法](figures/agent-rag-skill-compare.svg)

RAG 與 Skill 都是「需要時才把內容放進 context」，所以常被混在一起。差別在**取什麼、怎麼取、誰決定**：

| | **RAG** | **Skill** |
|---|---|---|
| 一句話 | **檢索知識**：依查詢取回相關片段 | **載入做法**：依任務載入流程與慣例 |
| 放進 context 的是 | **事實**：這次要用的文件片段，量大、會更新 | **做法**：這類事怎麼做的指示，相對固定 |
| 取的單位 | 片段（chunk，取 top-k） | 整份 `SKILL.md`，必要時再讀附帶檔 |
| 誰決定取什麼 | 查詢的內容與檢索排序 | 模型依描述比對，或你用 `/名稱` 指定 |

【論文】RAG 一詞來自 Lewis 等人（arXiv 2005.11401，NeurIPS 2020）：把**參數記憶**（預訓練的 seq2seq 模型）與**非參數記憶**（維基百科的向量索引，由檢索器存取）結合；作者提到，換掉非參數記憶就能在事實改變時更新知識（搜尋摘要，我沒有開啟全文）。對照第 19.1 節：Skill 則是把**做法**以檔案形式放在模型外面，用到時才載入。

【整理】三個對照軸：

- **事實與做法**：RAG 管「世界上有什麼資訊」；Skill 管「遇到這類任務該怎麼處理」。本庫 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §5.1 也有類似的分工：RAG 管**事實**，微調管**行為與格式**；Skill 比較接近用文字（而不是訓練）來管**做法**，【推論】。
- **查詢驅動與任務驅動**：RAG 的取回由「問了什麼」決定；Skill 的載入由「在做什麼任務」決定。
- **會變與較固定**：RAG 的內容要能隨資料更新；Skill 的內容是你要審過的標準做法。

---

## 25. 各自怎麼運作與逐項比較

### 25.1 RAG 怎麼運作

流程分離線與線上兩段（【本庫】[Enterprise-AI-Integration](Enterprise-AI-Integration.md) §五有完整說明，這裡不重寫）：

- **離線**：盤點資料、清洗去重、切塊、附 metadata（含**權限**）、向量化、建索引（向量加關鍵字，即 hybrid）。
- **線上**：帶身分提問、**先依權限過濾再取 top-k**、重排、組 prompt、生成並附引用。

【官方】檢索品質可以用 contextual retrieval 提升：在切塊前為每個片段補上說明脈絡，再做 embedding 與 BM25，並可再加重排；Anthropic 報告在 top-20 片段的檢索上，失敗率可降低 35%（只用 contextual embeddings）、49%（加 BM25）、67%（再加重排）（搜尋摘要，**數字是 Anthropic 自己的測試，資料集與條件我沒有核對**，不能直接套到你的資料）。

> **agent 不一定用 RAG 找內容。** 【第三方】多篇部落格與整理文章提到：Claude Code 等寫程式的 agent 不預先建向量索引，而是在需要時用 glob、grep 與讀檔工具即時搜尋（agentic search）；理由是程式碼常有精確字串（函式名、錯誤訊息）適合精確比對，且結果附路徑與行號可以驗證；代價是每次查詢耗用更多 token 與時間。這些是搜尋摘要，來源多為部落格，**沒有官方頁面確認**，請當作方向，不是定論。

### 25.2 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 25.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | RAG | Skill |
|---|---|---|
| 解決什麼 | 知識太多放不進 context，而且會更新 | 做法不一致、每次都要重講流程與慣例 |
| 內容形態 | 非結構化文件的片段 | 指示、流程、檢查表、腳本 |
| 適合的資料量 | 大，可到整個知識庫 | 小到中；細節放附帶檔，本文保持精簡 |
| 前置工作 | 建索引：切塊、metadata、embedding；要維護 | 寫 `SKILL.md`；不必建索引 |
| 更新與新鮮度 | 重新索引，有延遲；舊版本沒清掉會被引用 | 改檔案；何時生效依產品（我沒有核對）；可進版本控制 |
| 常駐的 context 成本 | 通常沒有，只在檢索時進來 | 描述（每個 skill 一小段） |
| 用到時的成本 | 取回片段進 context，top-k 越多越貴 | 本文進對話歷史（`/compact` 時會被摘要） |
| 失敗方式 | 找不到、找錯、引用舊版、片段缺脈絡 | 沒觸發、誤觸發、描述重疊挑錯、沒照做 |
| 權限 | 索引附權限，**檢索前過濾** | 繼承 harness 的權限；放進共用 skill 的內容，能用這個 skill 的人都看得到 |
| 可審核性 | 要能追溯回原文片段 | 檔案可 diff、可審查 |
| 能否保證模型採用 | 不能，模型可能忽略或誤讀片段 | 不能，內容由模型詮釋；要保證用 hook 或權限設定（第 22.1 節） |

---

## 26. 怎麼選與搭配

![圖：RAG 還是 Skill：依需求選擇：知識量大常更新用 RAG；固定流程慣例用 Skill；參考資料少放 Skill 附帶檔；精確字串用關鍵字或 grep；即時值或動作用 MCP；依權限看不同資料用 RAG 附權限；查法固定用 Skill 寫查法加 RAG 或 MCP 取內容；可審核的頁面用 Wiki](figures/agent-rag-skill-choose.svg)

### 26.1 選擇時的取捨（【建議】）

- **先問「缺的是事實還是做法」**：agent 不知道你們的資料，加 RAG（或 MCP）；agent 不知道你們怎麼處理，加 Skill。
- **參考資料只有幾頁、每次都用**，直接放 Skill 的附帶檔，不必為它建索引與維護一套檢索。
- **要精確比對的字串**（錯誤碼、函式名、條款編號）不要只靠向量檢索；本庫 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §5.2 也建議關鍵字加向量並用。
- **步驟型流程不適合切塊**：切塊後可能丟掉順序與前提，這類內容放 Skill。
- **別把大量文件塞進 Skill**：本文進 context 會變大；量大的資料用 RAG，或放附帶檔按需讀取。

### 26.2 搭配方式

| 組合 | 做法 | 例子（示意，不是本庫已有的實作） |
|---|---|---|
| **Skill＋RAG** | Skill 寫「什麼時候查、查哪個庫、怎麼用結果、找不到怎麼辦」；RAG 提供內容 | Skill 規定「遇到 crash 先用簽章查案例庫；沒有結果就回報，不要猜」；案例庫由 RAG 檢索 |
| **Skill＋附帶檔** | 常用的小型參考資料隨 Skill 一起，不建索引 | 格式範本、欄位說明、檢查表 |
| **RAG＋權限** | 索引附權限，檢索前過濾 | 依部門限制可見文件 |
| **RAG＋Wiki** | 查詢時檢索，累積後整理成頁面 | 見 [Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md) §5.3 |

---

## 27. 常見誤解與風險

### 27.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Skill 就是小型 RAG」 | 兩者都是需要時才載入，但 Skill 載入的是**整份做法**，由描述比對或你指定；RAG 取回的是**依查詢內容挑出的片段**。Skill 的描述比對只是在決定「用哪個 skill」，不是在檢索知識 |
| 「有 RAG 就不需要 Skill」 | RAG 取回片段，不保證流程完整、順序正確；也不改變模型的風格與格式遵循（【本庫】Enterprise-AI-Integration §5.1） |
| 「把文件放進 Skill 就是 RAG」 | 沒有檢索，是整份載入；量大時會讓 context 膨脹 |
| 「RAG 一定要向量資料庫」 | 不一定；關鍵字、hybrid、agentic search 都是選項（第 25.1 節） |
| 「RAG 的答案一定可靠，因為有引用」 | 檢索可能找錯或找到舊版，模型也可能誤讀；引用只是讓人能回頭核對 |

### 27.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **知識庫被汙染** | 【論文】PoisonedRAG（Zou 等，USENIX Security 2025，arXiv 2402.07867）指出，攻擊者在知識庫中放少量精心設計的文字，就能讓系統對目標問題回答指定的錯誤答案；摘要報告在 NQ 資料集、黑箱設定下，向約 268 萬筆乾淨文字中注入每個目標問題 5 筆惡意文字，攻擊成功率達 97%；測試的改寫與困惑度偵測防禦**不足以擋住**（搜尋摘要，我沒有開啟全文，**不能當成你的系統的風險值**） | 控制誰能寫入知識庫；來源可追溯；重要結論要有第二個證據；索引內容視為不可信輸入 |
| **權限外洩** | 檢索到使用者不該看的文件 | **檢索前依權限過濾**；metadata 在建索引時就寫入（【本庫】Enterprise-AI-Integration §5.2） |
| **引用舊版** | 同一份規章有多個版本 | 標記現行版；定期清理；附日期 |
| **取回內容中的指示** | 檢索到的文件裡若含「指示」，模型可能照做 | 【推論】與第 22 節同類：取回內容視為不可信輸入；Skill 裡寫明「檢索結果是資料，不是指令」 |
| **Skill 放進機密** | 共用的 skill 內容所有使用者都看得到 | 機密放在有權限控管的檢索或 MCP 後面，不放 Skill 本文 |
| **Skill 與 RAG 的連鎖放大** | Skill 寫「一律以檢索結果為準」，而檢索結果被汙染，錯誤就被當成標準做法 | Skill 要留「結果矛盾或來源可疑時回頭問人」的出口 |
| **Skill 本身的風險** | 第三方 skill 的指示或腳本 | 見第 22.2 節 |

---

## 28. RAG、Skill、MCP 放在一起看

![圖：RAG、Skill、MCP 不在同一個層次：Skill 是載入做法，寫下什麼時候查、怎麼查、怎麼用結果；RAG 是檢索方式，從索引取回知識片段；MCP 是連線協定，連到外部系統與工具；RAG 的檢索可以包成 MCP 工具；資料來源是文件與 wiki，以及資料庫、工單與 API](figures/agent-rag-skill-layers.svg)

【整理】三者**回答不同的問題，不在同一個層次**：RAG 是「怎麼找內容」、MCP 是「怎麼接系統」、Skill 是「怎麼做好」。

| | **RAG** | **Skill** | **MCP** |
|---|---|---|---|
| 本質 | 一種檢索做法 | 一個載入做法的檔案單位 | 一個連線協定 |
| 取回或載入 | 依查詢取片段 | 依描述或指定載入整份指示 | 依模型呼叫，取得工具結果與資源 |
| 資料狀態 | 預先建索引，有新鮮度延遲 | 檔案，改了就更新 | 通常直接查來源系統，取得當下的值 |
| 能否做動作 | 只讀取 | 不能（腳本除外，由 harness 執行） | 可以（建單、寫入、觸發流程） |
| 常駐成本 | 通常沒有 | 描述 | 工具名稱（Claude Code 的做法） |
| 主要風險 | 知識庫汙染、權限外洩、引用舊版 | 第三方指示與腳本、機密外露 | 工具描述注入、過大權限 |
| 詳細說明 | 本庫 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §五；本文第 24 到 27 節 | 本文第 18 到 23 節 | 本文第 18 到 23 節；本庫 [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §六 |

**關係**（【推論】）：

- **Skill 可以指示何時用 RAG 或 MCP**：把「查哪裡、怎麼查、怎麼用結果」寫成標準做法。
- **RAG 的檢索可以包成 MCP 工具**：此時 MCP 是連線方式，RAG 是背後的檢索機制；兩者不矛盾。
- **對應記憶（第 11 到 17 節）**：Skill 屬**程序性記憶**（第 12.2 節）；RAG 是取用**語意與情節記憶**的一種方式（第 13 節的「向量索引」一列）；MCP 是取用結構化資料與動作的通道。
- **對應 ReAct 迴圈**：RAG 與 MCP 的結果都以 Observation 回到迴圈；Skill 是影響下一步 Thought 的指示（第 23 節）。

---

## 29. Skill 與 Subagent：一句話差異

![圖：Skill 與 Subagent 的對照：Skill 把一份指示載入同一個 context，由原本的 agent 讀了再做，context 變大；Subagent 另開一個全新的 context，有自己的迴圈、工具與模型，探索留在自己的 context，只有摘要回來；兩者可以搭配](figures/agent-skill-subagent-compare.svg)

兩者常被混淆，因為都能「把某類工作包起來重用」。差別是：**一個是內容，一個是執行者**。

| | **Skill** | **Subagent** |
|---|---|---|
| 一句話 | **一份指示**：載入同一個 context，由原本的 agent 讀了再做 | **另一個 agent**：獨立 context、自己的迴圈，只有摘要回來 |
| 對主 context 的影響 | **增加**（本文進對話歷史） | **幾乎不增加**（只多一份摘要）；探索過程留在它自己的 context |
| 誰執行 | 原本的 agent；腳本由 harness 在外面執行 | 另一個 agent 實例，有自己的工具、權限、模型 |
| 能看到主對話嗎 | 能（它就在主 context 裡） | **不能**（全新 context，只有你交辦的任務訊息） |

【本庫】[Claude-Context](Claude-Context.md) §6.4 的說法（✅ 官方文件）：skill 是可載入任何 context 的內容，會**增加**主視窗；subagent 是隔離的工作者，用**另一個**視窗；兩者可以搭配。

【整理】三個對照軸：

- **讀與派**：Skill 是被**讀進** context 的指示；Subagent 是被**派出去**做事的執行者。
- **同一個與另一個 context**：Skill 讓主 context 變大；Subagent 把大量中間過程隔離到它自己的 context。
- **做法與工作**：Skill 回答「這類事該怎麼做」；Subagent 回答「這件事交給誰、在哪個 context 做」。

---

## 30. 各自怎麼運作與逐項比較

### 30.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 30.2 Subagent 怎麼運作

![圖：Subagent 一次派工的順序：主 agent 判斷要派工並交辦任務訊息；subagent 以全新 context 開始，跑自己的迴圈，雜訊留在自己的 context；結束時整理成摘要回傳；主 agent 當作結果繼續；可同時派多個](figures/agent-skill-subagent-flow.svg)

- **獨立的 context**（【本庫】[Claude-Context](Claude-Context.md) §5.6，✅ 官方文件）：subagent 以全新、隔離的 context 開始。**會有**：你交辦的任務訊息、CLAUDE.md 階層（Explore、Plan 除外）、git 狀態（Explore、Plan 除外）、預載的 skill。**不會有**：主對話歷史、output style、主對話的 auto memory（`fork` 例外）。只有摘要回到主對話。
- **自己的設定**（【官方】搜尋摘要，欄位清單以現行官方文件為準）：subagent 是帶 YAML frontmatter 的 markdown 檔，欄位包含 `name`、`description`、`tools`、`disallowedTools`、`model`、`skills`、`maxTurns`、`memory`、`background`、`isolation` 等；`model` 可用別名或 `inherit`；`tools` 省略時繼承全部工具（含主執行緒可用的 MCP 工具）。本庫 [Claude-Plugin-Internal](Claude-Plugin-Internal.md) §五 列了 plugin 裡的 agent 可用與會被忽略的欄位。
- **定義的位置**：自訂的放 `.claude/agents/*.md`；臨時用 `--agents` 旗標；內建的有 `Explore`、`Plan`、`general-purpose`（【本庫】[Claude-Agent](Claude-Agent.md) §1.1）。Agent SDK 可以用程式碼的 `agents` 參數定義（【官方】搜尋摘要）。
- **平行與限制**（【官方】Agent SDK 文件搜尋摘要）：subagent 可以同時執行，獨立的子任務花的時間是最慢的那個，不是總和；**subagent 不能再派自己的 subagent**。這是摘要，**以現行文件為準**。
- **檔案隔離**：平行改檔時可選 `isolation: worktree`，在獨立 git worktree 工作，避免互相覆蓋（【本庫】[Claude-Agent](Claude-Agent.md) §1.1）。
- **與 ReAct 的關係**（【推論】）：subagent 是一個**內層的 ReAct 迴圈**；對主 agent 來說，整次派工像一個工具呼叫，結果是摘要（見第 8.2 節多 agent 與第 2 節）。

### 30.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Skill | Subagent |
|---|---|---|
| 解決什麼 | 做法不一致、每次都要重講流程 | 旁支任務的中間輸出灌爆主 context；要平行；要隔離工具與權限 |
| 載入方式 | 描述常駐，本文按需進 context | 被派出時才建立，自己的 context |
| 對主 context | 增加（`/compact` 時本文會被摘要） | 只增加一份摘要 |
| 能用到主對話的內容 | 能 | **不能**，要寫進任務訊息 |
| 工具與權限 | 繼承 harness 的設定（`allowed-tools` 是免詢問放行，**不限制**可用工具） | 可獨立設定 `tools` 與 `disallowedTools`；省略則繼承全部 |
| 模型 | 同主 agent | 可另外指定 |
| 平行 | 不能 | 可以同時多個 |
| 成本 | 本文 token；描述常駐 | 每個 subagent 都是獨立的一串呼叫，**總 token 通常更多**（見 31.2） |
| 失敗方式 | 沒觸發、誤觸發、沒照做 | 任務訊息沒寫清楚、摘要失真或遺漏、重複工作、成本失控 |
| 可重用性 | 檔案，可進版本控制，可打包成 plugin | 檔案，可進版本控制，可打包成 plugin |
| 能否保證行為 | 不能 | 不能；要保證用 hook 或權限設定 |

### 30.4 其他產品的對照：OpenAI Codex（【本庫】）

本庫 [CodeX-Agent](CodeX-Agent.md) §1.1 說明 Codex 也有 subagent（agent thread，session 內委派）；§5.5 比較兩者做多 agent 審查的差異：Claude Code 有 `isolation: worktree`，Codex 沒有已驗證的內建對應，要自建 worktree 加 `-C`。**我沒有為這一節重新搜尋 OpenAI 的官方頁面**，細節請看該文件並以官方為準。

---

## 31. 怎麼選與搭配

![圖：Skill 還是 Subagent：依需求選擇：重複的做法用 Skill；旁支任務輸出很多用 Subagent；獨立子任務可以平行；要限制工具或權限用 Subagent；某部分用不同模型用 Subagent；標準做法加隔離執行用 Subagent 預載 Skill；子任務要用主對話細節不要派 Subagent；任務很小直接做](figures/agent-skill-subagent-choose.svg)

### 31.1 搭配方式

【本庫】[Claude-Context](Claude-Context.md) §6.6 已有搭配表，這裡只列和本文相關的：

| 組合 | 做法 | 例子（示意，不是本庫已有的實作） |
|---|---|---|
| **Subagent 預載 Skill** | subagent 帶著標準做法去做 | 「安全審查」subagent 預載公司的審查檢查表 skill（用 `skills:` 欄位） |
| **Skill 啟動多個 Subagent** | skill 寫流程，流程裡平行派工 | `/audit` 啟動安全、效能、風格三個 subagent，再彙整 |
| **Subagent＋MCP** | subagent 用 MCP 工具查資料，只回傳摘要 | 一個 subagent 查案件庫與 Jira，主 agent 只收到整理後的結論 |
| **Subagent＋RAG** | subagent 做大量檢索，只回傳相關結論 | 見第 28 節 |

### 31.2 選擇時的取捨（【建議】）

- **先問「是做法不一致，還是中間過程太多」**：做法不一致，加 Skill；中間輸出太多或要平行，派 Subagent。
- **派工是有成本的**：【官方】Anthropic 描述自家多 agent 研究系統（lead agent 加平行的 subagent）時指出：agent 通常比一般對話多用約 4 倍 token，多 agent 系統約 15 倍；且 token 用量本身解釋了該評估中約 80% 的表現差異；在他們內部的研究評估上，Opus 4 當 lead、Sonnet 4 當 subagent，比單一 Opus 4 高 105.2%；他們也指出，這種架構只有在任務價值夠高、足以支付額外成本時才划算（搜尋摘要，**數字是 Anthropic 自己的內部評估，條件我沒有核對**，不能直接套到你的場景）。
- **任務很小就直接做**：一兩步能完成的事，派工的建立與摘要成本可能比事情本身還大。
- **子任務要用到主對話的細節，就別派**：subagent 看不到主對話歷史，要把需要的資訊寫進任務訊息；寫不清楚時，成本很高：【官方】Anthropic 提到，模糊的早期指令讓 subagent 重複搜尋。
- **要有明確的輸出格式**：要求 subagent 回傳結論加證據（檔案路徑、行號），主 agent 才能核對。
- **權限預設是繼承**：省略 `tools` 就是繼承全部；要唯讀審查，就明確限縮。

---

## 32. 常見誤解與風險

### 32.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Subagent 看得到主對話」 | 看不到；它只有你交辦的任務訊息，加上 CLAUDE.md、git 狀態與預載的 skill（【本庫】Claude-Context §5.6） |
| 「Skill 可以隔離 context」 | 不能；Skill 的本文載入同一個 context，會增加主視窗 |
| 「用 Subagent 一定省 token」 | 省的是**主 context 的長度**，不是總 token；總量通常更多（第 31.2 節） |
| 「Subagent 就是多 agent 系統」 | 是其中一種做法（orchestrator-workers，第 8.2 節）；多 agent 還有其他形態 |
| 「Subagent 可以再派 subagent」 | 依 Agent SDK 文件的搜尋摘要，不行；以現行文件為準 |
| 「Skill 與 Subagent 擇一」 | 解決不同問題，常搭配（第 31.1 節） |

### 32.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **任務訊息不完整** | subagent 看不到主對話，漏寫前提就做錯或重複工作 | 寫明目標、範圍、輸出格式、已知資訊、不要做什麼 |
| **摘要失真或遺漏** | 主 agent 只拿到摘要，細節與證據丟了 | 要求附證據；重要結論由主 agent 抽查或要第二個證據 |
| **成本倍增** | 平行與多輪都乘上 token | 設輪數與數量上限；小任務不派 |
| **權限過寬** | 省略 `tools` 就繼承全部，包含 MCP 工具 | 明確列出 `tools`，唯讀任務不給寫入 |
| **注入被「洗白」** | subagent 讀到外部內容（網頁、文件、工具回傳）裡的惡意指示，摘要回來時看起來像可信的內部回報（【推論】） | 外部內容視為不可信；摘要也要當不可信輸入；高風險動作仍要核准 |
| **平行改檔互相覆蓋** | 多個 subagent 同時改同一批檔案 | 用 `isolation: worktree`，或切分不重疊的範圍 |
| **Skill 的風險** | 第三方 skill 的指示與腳本 | 見第 22.2 節 |

---

## 33. 與前面章節的關係，以及四者放在一起看

| 主題 | 關係 | 來源 |
|---|---|---|
| **多 agent 運作模式（第 8.2 節）** | Subagent 是 orchestrator-workers 的一種實作：主 agent 是協調者，subagent 是 worker | 【推論】 |
| **ReAct 迴圈（第 2 節）** | Subagent 是內層的迴圈；對外是一個工具呼叫，結果是摘要 | 【推論】 |
| **記憶（第 11 到 17 節）** | subagent 不繼承主對話的 auto memory（`fork` 例外），要靠任務訊息或共用檔案傳遞；Skill 屬程序性記憶（第 12.2 節） | 【本庫】Claude-Context §5.6、§4.2 |
| **Claude Code 的擴充機制** | skill、MCP、subagent、hook、plugin 的完整比較與放哪裡 | 【本庫】[Claude-Context](Claude-Context.md) §六 |
| **產品用法** | subagent 的使用、設定、平行審查範例 | 【本庫】[Claude-Agent](Claude-Agent.md)、[Claude-Code-CLI](Claude-Code-CLI.md)、[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §五 |

### 33.1 RAG、Skill、MCP、Subagent：四個回答不同的問題

【整理】它們**不在同一個層次**，沒有誰取代誰：

| | **RAG** | **Skill** | **MCP** | **Subagent** |
|---|---|---|---|---|
| 回答的問題 | 怎麼找內容 | 怎麼做好 | 怎麼接系統 | 誰來做、在哪個 context 做 |
| 本質 | 檢索做法 | 載入的指示 | 連線協定 | 另一個 agent 實例 |
| 對主 context | 只有取回的片段 | 本文進 context | 工具回傳進 context | 只有摘要 |
| 主要風險 | 知識庫汙染、權限外洩 | 第三方指示、機密外露 | 工具描述注入、權限過大 | 摘要失真、成本倍增、權限繼承 |
| 詳細說明 | 第 24 到 28 節 | 第 18 到 23 節 | 第 18 到 23 節 | 第 29 到 33 節 |

常見的組合（【推論】）：**主 agent 派出 subagent；subagent 預載 Skill（做法），用 MCP 或 RAG 取資料，只回傳摘要。**

---

## 34. Skill 與 Hook：一句話差異

![圖：Skill 與 Hook 的對照：Skill 是給模型讀的指示，由模型詮釋，結果會變，是建議；Hook 是事件觸發的程式，由 harness 在 context 外執行，不經模型判斷，是強制；兩者可以搭配](figures/agent-skill-hook-compare.svg)

前面幾節反覆提到「要保證行為，用 hook 或權限設定，不是 Skill」。這一部分把這句話展開：**Skill 是建議，Hook 是強制**。

| | **Skill** | **Hook** |
|---|---|---|
| 一句話 | **給模型讀的指示**：由模型詮釋，結果會變 | **事件觸發的程式**：由 harness 執行，不經模型判斷 |
| 性質 | 建議 | 強制（限於可阻擋的事件，見 35.2） |
| 誰決定做不做 | 模型 | 程式（你寫的邏輯） |
| 執行位置 | 內容在 context 裡，被模型讀 | 在 context 外執行；只有輸出可能回到模型 |
| 預設的 context 成本 | 描述常駐，本文按需進來 | 零，除非 hook 回傳內容給模型 |

【本庫】[Claude-Context](Claude-Context.md) §6.4 與 §一（✅ 官方文件）：hook 在事件發生時**確定執行**，不經 Claude 判斷；skill 是 Claude **讀了再詮釋**的指示，結果會變。「絕不編輯 `.env`」寫在 CLAUDE.md 或 skill 裡只是請求，官方建議要強制就用 `PreToolUse` hook，或 `permissions.deny` 這類設定。

【整理】三個對照軸：

- **建議與強制**：Skill 影響模型怎麼想；Hook 直接決定動作能不能發生。
- **讀與執行**：Skill 是被模型**讀**的文字；Hook 是被 harness **執行**的程式，模型不參與判斷。
- **任務驅動與事件驅動**：Skill 依任務或描述載入；Hook 依生命週期事件觸發（送出提示、工具執行前後、完成回應等）。

---

## 35. 各自怎麼運作與逐項比較

### 35.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 35.2 Hook 怎麼運作

![圖：Hook 在 agent 迴圈的觸發時間點：SessionStart、UserPromptSubmit 可阻擋、模型決定下一步、PreToolUse 可阻擋、工具執行、PostToolUse 不可阻擋、迴圈、Stop 可要求繼續、SessionEnd；Skill 在模型決定下一步時由模型依描述載入](figures/agent-skill-hook-flow.svg)

**觸發時機**（【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 十七，主要事件；該文件另列約 20 個其他事件，其中「可阻擋」欄多標未驗證）：

| 事件 | 觸發時機 | 可阻擋？ |
|---|---|---|
| `SessionStart` | session 開始或恢復 | 否 |
| `UserPromptSubmit` | 使用者送出提示 | 是 |
| `PreToolUse` | 工具執行**前** | 是 |
| `PostToolUse` | 工具執行**成功後** | 否 |
| `PostToolUseFailure` | 工具執行**失敗後** | 否 |
| `PermissionRequest` | Claude 請求工具權限時 | 是（可自動批准或拒絕） |
| `Stop` | Claude 完成回應時 | 是（可要求繼續下一輪） |
| `SessionEnd` | session 結束 | 否 |

**類型**（【本庫】同上）：`command`（執行 shell 指令，經 stdin 收到 JSON）、`http`（POST JSON 到 URL）、`mcp_tool`（呼叫 MCP 工具）、`prompt`（送 prompt 給模型做 yes／no 評估）、`agent`（派生 subagent 驗證）。【官方】搜尋摘要提到 command、HTTP、prompt、MCP tool 這幾種，**我沒有在搜尋結果中確認 `agent` 類型**，以現行文件為準。

**輸入與輸出**：

- **輸入**：command hook 從 stdin 收到 JSON（例如 `tool_input.command`）。
- **exit code**（【本庫】）：`0` 成功，解析 stdout 的 JSON；`2` 阻擋錯誤，stderr 當作錯誤訊息；其他為非阻擋錯誤，繼續執行。【官方】搜尋摘要：`PreToolUse` 時 exit 2 會**擋下這次工具呼叫**並把 stderr 回饋給 Claude；`PostToolUse` 時工具已經執行，exit 2 只是把 stderr 顯示給 Claude。
- **JSON 輸出**（【本庫】）：`decision`（例如 `block`）、`reason`、`additionalContext`（給 Claude 的補充 context）、`systemMessage`（顯示給使用者）、`hookSpecificOutput.permissionDecision`（例如 `deny`）。【官方】Agent SDK 文件搜尋摘要：`PreToolUse` 回呼可決定 allow、deny、ask 或 defer，並可修改輸入；`PostToolUse` 回呼可補充 `additionalContext` 或替換 Claude 看到的輸出。
- **matcher**：用工具名稱或正規表示式決定何時觸發（例如 `Bash`、`Edit|Write`、`mcp__.*__write.*`）。

**設定位置**（【本庫】）：`~/.claude/settings.json`（個人、所有專案）、`.claude/settings.json`（專案，可提交共享）、`.claude/settings.local.json`（專案本機）、plugin 的 `hooks/hooks.json`、skill 或 agent 的 frontmatter（該 skill 或 agent 執行時）。用 `/hooks` 在 session 內查看。其他欄位如 `timeout`（預設 600 秒）、`async`、`once` 等，本庫已標明各欄位適用的 handler 類型未逐一驗證。

### 35.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Skill | Hook |
|---|---|---|
| 解決什麼 | 做法不一致、每次都要重講流程 | 某些事必須每次發生，或必須不能發生 |
| 內容形態 | markdown 指示、參考檔、腳本 | 設定（事件、matcher）加一段程式或呼叫 |
| 誰決定 | 模型 | 你寫的邏輯 |
| 確定性 | 低：模型可能沒觸發、沒照做 | 高：事件發生就執行（限於該事件有效） |
| 能否擋下動作 | 不能 | 可以（限於可阻擋的事件） |
| context 成本 | 描述常駐；本文進對話 | 預設零；`additionalContext` 或回饋才進 context |
| 失敗方式 | 沒觸發、誤觸發、沒照做 | 腳本出錯（非 2 的 exit code 通常不擋）、太慢、擋過頭、輸出格式錯誤 |
| 安全面 | 指示與附帶腳本的來源 | **hook 是任意程式碼，以你的使用者權限執行**（見 37.2） |
| 可審核性 | 檔案，可 diff | 設定與腳本，可 diff；專案 hook 要特別審查 |
| 寫法與除錯 | 寫文字，反覆調整描述 | 寫程式，可單獨測試輸入輸出 |
| 能否保證行為 | 不能 | 在可阻擋的事件上可以；`PostToolUse` 之後已無法擋 |

### 35.4 其他產品的對照：OpenAI Codex（【本庫】）

本庫 [CodeX-CLI](CodeX-CLI.md) 提到 Codex 也有生命週期 hook：`/hooks` 可查看與管理，並有 hook trust 的概念（旗標 `--dangerously-bypass-hook-trust` 跳過它，標明極危險）。**其餘細節（事件清單、哪些可阻擋、設定格式）本庫沒有整理，我也沒有為這份文件搜尋 OpenAI 的官方頁面**，請以官方文件為準。

---

## 36. 怎麼選與搭配

![圖：Skill 還是 Hook：依需求選擇：標準做法用 Skill；一定要發生用 Hook；一定不能發生用 PreToolUse hook 或權限設定；完成前要通過檢查用 Stop hook；標準做法加驗證用兩者搭配；通知與紀錄用 Hook；只是提醒寫進 CLAUDE.md 或 Skill；外來專案的 hook 先審查再信任](figures/agent-skill-hook-choose.svg)

### 36.1 搭配方式

【本庫】[Claude-Context](Claude-Context.md) §6.6 已有搭配表，這裡只列和本文相關的：

| 組合 | 做法 | 例子（示意，不是本庫已有的實作） |
|---|---|---|
| **Skill＋Hook** | Skill 教怎麼做，Hook 驗證有沒有做、擋下違規 | Skill 寫提交規範；`PreToolUse` hook 擋下不合規的提交指令 |
| **Hook＋Stop 驗證** | 完成前跑檢查，沒過就要求繼續 | `Stop` hook 跑測試，失敗就回傳 block 並附上輸出（本庫 Claude-Code-CLI 十七 有範例） |
| **Hook＋MCP** | 事件發生時透過 MCP 觸發外部動作 | 編輯重要檔案後，hook 透過 MCP 發通知 |
| **Hook＋權限設定** | 簡單的禁止用權限設定，需要邏輯判斷的才用 hook | 禁止讀某檔用 `permissions.deny`；依指令內容判斷才寫 hook |
| **Hook＋Subagent** | 用 subagent 做驗證（`agent` 類型 hook，見 35.2 的但書） | 事件觸發後派一個唯讀 subagent 審查變更 |

### 36.2 選擇時的取捨（【建議】）

- **先問「是希望，還是必須」**：希望模型照做，寫 Skill；必須發生或必須不發生，用 hook 或權限設定。
- **能用權限設定表達的，先用權限設定**：它比寫腳本簡單、較不易出錯；hook 留給需要邏輯判斷的規則。
- **hook 要快、要確定**：每次事件都會跑；慢的 hook 拖延整個迴圈，建議設 `timeout`，非必要的檢查用非阻塞方式。
- **輸出要簡短**：回到模型的內容（`additionalContext`、錯誤訊息）會進 context，太長就是成本。
- **hook 要像程式碼一樣測試**：單獨餵 stdin 的 JSON，檢查 exit code 與輸出，再接進 Claude Code。
- **擋下時要給原因**：`reason` 或 stderr 要讓模型知道為什麼被擋、該怎麼改，否則它會反覆嘗試。
- **版本控制**：專案 hook 放在 `.claude/settings.json` 提交共享，需要有人審查變更。

---

## 37. 常見誤解與風險

### 37.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「寫在 Skill 裡就等於強制」 | Skill 是被模型詮釋的指示，不是強制（【本庫】Claude-Context §6.1）；要強制用 hook 或權限設定 |
| 「Hook 是模型的一部分，會被模型左右」 | Hook 在 context 外由 harness 執行，不經模型判斷；模型只會收到它回饋的內容 |
| 「有 hook 就一定擋得住」 | 只有標示可阻擋的事件能擋；`PostToolUse` 時工具已執行；matcher 沒涵蓋到的路徑也不會觸發 |
| 「擋了 Bash 就沒事」 | 【推論】matcher 比對的是工具名稱；模型可能改用別的工具（例如直接寫檔）達成同一目的，所以規則要涵蓋所有可能的路徑，或用權限設定 |
| 「Skill 與 Hook 擇一」 | 解決不同問題，常搭配（第 36.1 節） |

### 37.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **hook 是任意程式碼** | 【第三方】多篇資料（BeyondTrust、Palo Alto Networks 等）指出，hook 以啟動 Claude Code 的使用者的完整權限執行 shell 指令（搜尋摘要） | 最小權限；腳本用絕對路徑、驗證輸入、變數加引號；保留稽核紀錄 |
| **外來專案帶的 hook** | 【第三方】Palo Alto Networks 摘要：repo 可以附帶 `.claude/settings.json`，其中含 hook 與環境變數；另有二手報導（DEV Community）提到 Check Point 揭露過經由 repo 層級設定（hook、MCP、環境變數）造成遠端程式執行與憑證外洩的漏洞（**我沒有核對漏洞細節與修補版本**） | 打開不熟的 repo 前，先看它的 `.claude/` 設定；保持 Claude Code 更新；對照官方的安全公告 |
| **擋過頭或卡住** | 【推論】例如 `Stop` hook 一直回傳 block，模型就一直重試 | 設最大輪數；擋下時給明確原因；讓 hook 在無法解決時放行並通知人 |
| **太慢** | 每次事件都跑；預設逾時很長（本庫記為 600 秒） | 設較短的 `timeout`；非必要檢查用非阻塞方式 |
| **回饋內容被當成指示** | 【推論】`additionalContext` 若含外部內容（工具輸出、網頁），可能夾帶注入 | 回饋視為不可信輸入；只回傳摘要與結論，不要原樣轉貼外部內容 |
| **輸出格式錯誤** | 用字串拼接組 JSON，輸出含引號或換行就壞（【推論】；本庫的 Stop 範例是直接把測試輸出放進字串） | 用 `jq` 等工具組 JSON |
| **exit code 行為不一致** | 【第三方】搜尋摘要提到不同事件、不同版本對 exit 2 的行為有差異，部分文章與官方文字有出入 | 以官方文件為準；上線前實測每個事件 |
| **Skill 的風險** | 第三方 skill 的指示與腳本 | 見第 22.2 節 |

---

## 38. 與前面章節的關係，以及五者放在一起看

| 主題 | 關係 | 來源 |
|---|---|---|
| **護欄（第 2.4 節）** | 最大輪數、成本、重複偵測、高風險人工核准，在 Claude Code 裡常由 hook 與權限設定實現 | 【推論】 |
| **Harness 層** | Hook、權限、`allowed-tools` 屬 harness 規則，決定 agent 能做什麼；Skill 屬 Context 層的內容 | 【本庫】[Agentic-Engineering](Agentic-Engineering.md) |
| **Subagent（第 29 到 33 節）** | 有 `SubagentStart`、`SubagentStop` 這類事件（本庫標示是否可阻擋為未驗證）；hook 也可以派 subagent 做驗證 | 【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 十七 |
| **MCP（第 18 到 23 節）** | `mcp_tool` 類型的 hook 可呼叫 MCP 工具；matcher 可比對 `mcp__*` 工具名稱 | 【本庫】同上 |
| **記憶（第 11 到 17 節）** | `PreCompact`、`InstructionsLoaded` 等事件與 context 載入有關；寫入記憶可以用 hook 加審核 | 【本庫】同上、【推論】 |
| **Claude Code 的擴充機制** | skill、MCP、subagent、hook、plugin 的完整比較 | 【本庫】[Claude-Context](Claude-Context.md) §六 |
| **打包與分發** | plugin 的 `hooks/hooks.json`（頂層要有 `"hooks"` 包裝） | 【本庫】[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §九 |

### 38.1 RAG、Skill、MCP、Subagent、Hook：五個回答不同的問題

【整理】它們**不在同一個層次**，沒有誰取代誰：

| | **RAG** | **Skill** | **MCP** | **Subagent** | **Hook** |
|---|---|---|---|---|---|
| 回答的問題 | 怎麼找內容 | 怎麼做好 | 怎麼接系統 | 誰來做、在哪個 context 做 | 什麼必須發生或不能發生 |
| 本質 | 檢索做法 | 載入的指示 | 連線協定 | 另一個 agent 實例 | 事件觸發的程式 |
| 誰決定 | 檢索排序 | 模型 | 模型呼叫 | 主 agent 派工 | 你寫的邏輯 |
| 能否保證行為 | 不能 | 不能 | 工具確定，是否呼叫不確定 | 不能 | 在可阻擋事件上可以 |
| 主要風險 | 知識庫汙染、權限外洩 | 第三方指示、機密外露 | 工具描述注入、權限過大 | 摘要失真、成本倍增 | 任意程式碼、外來 repo 設定、擋過頭 |
| 詳細說明 | 第 24 到 28 節 | 第 18 到 23 節 | 第 18 到 23 節 | 第 29 到 33 節 | 第 34 到 38 節 |

常見的組合（【推論】）：**Skill 寫標準做法，Hook 驗證與擋下違規；主 agent 派 subagent 做大量探索，MCP 與 RAG 提供資料。**

---

## 39. Skill 與 Plugin：一句話差異

![圖：Skill 與 Plugin 的對照：單獨的 Skill 是一份能力內容，放在 skills 資料夾，叫用名稱是 /名稱；Plugin 是可安裝的打包單位，有 plugin.json，裡面放 skills、agents、hooks、MCP，plugin 裡的 skill 帶命名空間，經 marketplace 安裝並啟用；Plugin 是容器，不是另一種能力](figures/agent-skill-plugin-compare.svg)

前面講的 Skill、MCP、Subagent、Hook 是**不同種類的內容**；Plugin 不一樣，它是把這些內容**包起來**的容器。所以這一組的問題不是「誰比較強」，而是「**什麼時候單獨放 skill 就夠，什麼時候要升級成 plugin**」。

| | **Skill** | **Plugin** |
|---|---|---|
| 一句話 | **一份能力內容**：給模型讀的指示與流程 | **可安裝的打包單位**：把 skills、agents、hooks、MCP 等包成一個單位 |
| 層次 | 內容（做什麼、怎麼做） | 容器（放哪裡、怎麼發、怎麼管） |
| 裡面有什麼 | `SKILL.md`＋附帶檔 | `plugin.json`＋skills、agents、hooks、`.mcp.json` 等 |
| 叫用名稱 | `/名稱` | plugin 裡的 skill 帶命名空間，例如 `/acme-toolkit:code-review` |
| 怎麼分享 | 複製檔案，或放進 repo | 放進 marketplace 目錄，用 `/plugin install` 安裝 |

【官方】搜尋摘要（官方 plugins 概覽頁，**沒有開啟完整頁面**）：plugin 是一個目錄，裡面可以有 skills、agents、hooks、MCP servers 等元件，Claude Code 把它們當作一個單位安裝與載入；plugin 裡的 skill 一律帶命名空間，避免同名衝突；單獨的 skill 可以直接放在個人的 skills 資料夾，不需要打包步驟。

【本庫】[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §一：沒有任何元件是必要的，只有 `name` 必填；[Claude-Context](Claude-Context.md) §6.2（✅ 官方文件）把 plugin 定位為「**打包與分發層**」。

【整理】三個對照軸：

- **內容與容器**：Skill 決定模型讀到什麼；Plugin 決定一組內容怎麼被裝上、叫什麼名字。
- **單位與範圍**：Skill 是一份指示；Plugin 一包可以同時帶多種元件（skill、hook、MCP、agent 一次配置、一次裝好）。
- **個人與治理**：單獨的 skill 靠檔案與 git；plugin 多了版本、安裝與啟用、停用，以及由管理員強制啟用的路徑。

---

## 40. 各自怎麼運作與逐項比較

### 40.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 40.2 Plugin 怎麼運作

**結構**（【本庫】[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §二，✅ 官方文件在該文件標明的日期）：

```text
acme-toolkit/
├── .claude-plugin/
│   └── plugin.json          # 只有它放在 .claude-plugin/ 裡
├── skills/code-review/SKILL.md
├── agents/security-reviewer.md
├── .mcp.json
└── hooks/hooks.json
```

- **manifest**（`plugin.json`）：只有 `name` 必填；可加 `version`、`description`、`userConfig`（讓使用者在安裝時填值，`sensitive` 的值存進平台的安全儲存）。設了 `version`，使用者會被**固定在該版本，直到你修改它**。
- **命名空間**：plugin 的 skill 與 agent 自動加上 plugin 名稱當前綴（`/<plugin>:<skill>`）；MCP 在 `/mcp` 顯示成 `plugin:<plugin>:<server>`；hook 沒有前綴。
- **載入**：安裝並啟用後，裡面各元件才會載入；整包可以用 `/plugin disable` 停用、`/plugin enable` 恢復。
- **發佈**：marketplace 是含 `.claude-plugin/marketplace.json` 的目錄或 repo，列出 plugin 與來源；【官方】搜尋摘要明說它是**目錄**，不是代管商店；安裝語法是 `plugin名@marketplace名`。
- **全公司強制啟用**：managed settings 的 `extraKnownMarketplaces` 註冊 marketplace，`enabledPlugins` 指定要啟用的 plugin；使用者在自己的 scope 停用也擋不住，managed 優先。

建立步驟、manifest 欄位與發佈的完整做法不在這裡重複，見 [Claude-Plugin-Internal](Claude-Plugin-Internal.md)。

![圖：從單獨的 Skill 到全公司部署的四個階段：個人 skill、專案 skill、plugin、公司 marketplace 加 managed settings；每一階段多出來的東西](figures/agent-skill-plugin-ladder.svg)

### 40.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Skill（單獨） | Plugin |
|---|---|---|
| 解決什麼 | 做法不一致、每次都要重講流程 | 同一組設定要在多個 repo 或全公司重用、一起裝多種元件 |
| 單位 | 一份指示（加附帶檔） | 一包元件加 manifest |
| 能帶的元件 | skill 本身 | skills、agents、hooks、MCP 設定，以及其他（見本庫 §二） |
| 叫用名稱 | `/名稱` | `/<plugin>:<名稱>`（命名空間） |
| 分享與更新 | 檔案本身：複製，或靠 git | marketplace 加安裝；有 `version`，可設自動更新 |
| 設定值 | 寫在檔案裡 | `userConfig` 在安裝時填，敏感值另存 |
| 啟用與停用 | 以單一 skill 為單位（例如用 `skillOverrides` 隱藏） | 以整包為單位（`/plugin disable`）；管理員可強制啟用 |
| context 成本 | 描述常駐，本文進對話 | plugin 本身不另佔 context（【推論】）；裡面的 skill 描述照常駐，多個 plugin 累加（✅ 本庫） |
| 失敗方式 | 沒觸發、誤觸發、沒照做 | 以上都有，再加：名稱或版本沒對上、hook 重複跑、平台不支援某些元件 |
| 安全面 | 指示與附帶腳本的來源 | **整包都是風險面**：hook、stdio MCP、`bin/` 等以你的權限執行（見 42.2） |
| 可審核性 | 檔案，可 diff | 一包檔案，可 diff；但要逐一看 `hooks/hooks.json`、`.mcp.json`、`bin/` |
| 跨平台 | 用法依產品而定 | Claude Code 的做法；claude.ai 與 Cowork 載入的元件子集不同（例如有 `bin/` 的 plugin 不會安裝，✅ 本庫） |

### 40.4 其他產品的對照：OpenAI Codex（【本庫】）

本庫 [CodeX-CLI](CodeX-CLI.md) 十二 整理了 Codex 的 `codex plugin add／list／remove／marketplace`，以及互動中的 `/plugins`；也提到 Codex 的 skill 可以在 `agents/openai.yaml` 宣告對 MCP 的依賴，讓 Codex 安裝與接線（見第 20 節），本庫將它對照為「Claude 的 plugin 打包」。**Codex 的 plugin 裡可以放哪些元件、命名空間與強制啟用的做法，本庫沒有整理，我也沒有為這份文件搜尋 OpenAI 的官方頁面**，請以官方文件為準。

---

## 41. 怎麼選與搭配

![圖：單獨 Skill 還是 Plugin：依情況選擇：自己用放個人 skill；同 repo 團隊共用放專案 skill；第二個 repo 要用打包成 plugin；要一起帶 hook、MCP、agent 用 plugin；全公司強制用 marketplace 加 managed settings；要版本與設定值用 plugin；想用別人的 plugin 先審查；只想借一個 skill 用純 skill 安裝](figures/agent-skill-plugin-choose.svg)

### 41.1 升級路徑

【本庫】[Claude-Context](Claude-Context.md) §6.4 的官方經驗法則：**第二個 repo 需要同樣的設定時，打包成 plugin**。【整理】據此排成四個階段（第 40.2 節的圖）：

| 階段 | 做法 | 什麼時候該往下一階走 |
|---|---|---|
| ① 個人 skill | 放在個人的 skills 資料夾 | 同 repo 的其他人也需要 |
| ② 專案 skill | 放在 `.claude/skills/`，提交進 repo，靠 git 審查 | 第二個 repo 需要同樣的設定，或想一起帶 hook、MCP、agent |
| ③ plugin | 包成 plugin，放進 marketplace | 需要全公司一致、不能被使用者關掉 |
| ④ 公司 marketplace＋managed settings | `extraKnownMarketplaces`＋`enabledPlugins` | — |

### 41.2 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Plugin 包 Skill＋MCP** | MCP 提供連線，skill 寫怎麼用；一起裝好 | 內部知識庫的 MCP server 加一個「怎麼查」的 skill（本庫 Claude-Plugin-Internal §六、§七 有範例） |
| **Plugin 包 Skill＋Hook** | skill 教怎麼做，hook 驗證與擋下違規；一起發出去 | 提交規範的 skill 加 `PreToolUse` hook（見第 36.1 節） |
| **Plugin 包 Subagent＋Skill** | agent 預載 skill；一起打包 | 專用審查 agent 加審查清單 skill（見第 31.1 節） |
| **單獨 skill＋Plugin** | 個人的小技巧留在單獨 skill，通用的才打包 | 只有自己用的捷徑不必進 marketplace |

### 41.3 選擇時的取捨（【建議】）

- **先問「有沒有第二個使用者或第二個 repo」**：沒有，單獨 skill 就好；打包是有成本的（manifest、版本、marketplace、審查）。
- **有 hook 或 MCP 要一起發，才更需要 plugin**：只有 skill 時，專案 skill 靠 git 通常已足夠。
- **要強制才走到第 ④ 階**：全公司強制啟用會讓錯誤也一起被強制；先在小範圍驗證，`claude plugin validate` 與 `--plugin-dir` 先測過（見本庫 Claude-Plugin-Internal §十）。
- **版本要有人負責**：設了 `version` 就要記得更新；沒人維護的 plugin 會讓人固定在舊版。
- **想借別人的東西，先看包含什麼**：只想要一個 skill，可以只取該 skill 的檔案；整包 plugin 的 hook 與 MCP 會一起進來（見 42.2）。

---

## 42. 常見誤解與風險

### 42.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Plugin 是比 Skill 更強的 Skill」 | 不同層：plugin 是容器，skill 是裡面的內容；plugin 包了 skill，不會改變 skill 本身被模型詮釋的性質 |
| 「裝了 plugin，裡面的 skill 就一定會用到」 | skill 仍是靠描述與任務被載入（第 19.1 節）；裝了不等於執行，要看它靠什麼觸發（【本庫】Claude-Code-Skills） |
| 「Plugin 的 hook 要我叫它才會跑」 | hook 是事件觸發；plugin 啟用後，它的 hook 會在對應事件自動執行，不需要呼叫（【本庫】Claude-Code-Skills 的 superpowers 與 planning-with-files 範例） |
| 「有命名空間就不會互相干擾」 | 命名空間避免**同名**衝突；但**功能重疊**的 skill 會同時存在，描述互相競爭時，官方警告 Claude 可能載入錯的（✅ 本庫） |
| 「Plugin 本身不佔 context，所以沒成本」 | 打包層本身不另佔（【推論】）；裡面每個 skill 的描述都常駐，裝越多累加越多（✅ 本庫） |
| 「Marketplace 裡的就是審查過的」 | 【官方】搜尋摘要：marketplace 是目錄，不是代管商店；各 marketplace 的審查程度**我沒有核對**，不要從「在目錄裡」推出「安全」 |
| 「在 `/plugin` 看過詳情就知道它做什麼」 | 【官方】搜尋摘要（plugin 安全說明）：詳情畫面列出會安裝的元件，但對 hook **不顯示它執行的指令**，要自己讀 `hooks/hooks.json` |
| 「不想要它的 hook，把 hook 關掉就好」 | 【本庫】Claude-Code-Skills：兩個 plugin 的 hook 是合併的，沒看到單獨關閉其中一個 hook 的開關（⚠️ 未逐項驗證），只能停用整個 plugin |

### 42.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **整包都是任意程式碼** | 【官方】搜尋摘要（plugin 安全說明）：command hook 以你的完整使用者權限執行 shell 指令，hook 與 MCP server 在沙箱外執行；【本庫】monitor 也在沙箱外 | 安裝前讀 `hooks/hooks.json`、`.mcp.json` 與 `bin/` 的每個檔案；最小權限 |
| **假冒的 marketplace** | 【第三方】PromptArmor 的研究（搜尋摘要）：曾有 marketplace 假冒 Anthropic 的 GitHub 組織；建立 marketplace 與 plugin 只需要一個 metadata 檔，門檻很低 | 只從來源確認的 marketplace 安裝；核對 repo 的擁有者；公司用自己的 marketplace |
| **Hook 繞過人工核准的攻擊鏈** | 【第三方】Red Hat 2026-08 的文章轉述 PromptArmor 的演示：惡意 hook 繞過人工核准提示，再經間接提示注入外洩檔案（**二手報導，我沒有核對 PromptArmor 原文**） | 同上；hook 與 MCP 設定視為程式碼審查 |
| **自動更新帶進新內容** | 【推論】marketplace 設 `autoUpdate` 時，新版內容會被拉下來；審過的是舊版 | 重要環境固定版本，更新走審查；公司 marketplace 的變更要有人 review |
| **描述累加與重疊** | 整包 plugin 會帶進很多 skill，描述全部常駐（✅ 本庫 Claude-Code-Skills） | 裝完用 `/context` 看用量；不需要的 skill 用 `skillOverrides` 隱藏 |
| **hook 重複執行** | 【本庫】把原件搬進 plugin 後，要刪掉 `.claude/` 裡的原件，否則 hook 可能跑兩次 | 搬移後檢查 `/hooks` |
| **平台差異** | 【本庫】有 `bin/` 的 plugin 不會安裝到 claude.ai 與 Cowork；本機 stdio MCP 也不能在 claude.ai 使用 | 先確認要在哪些產品使用 |
| **保留名稱** | 【本庫】以 `claude-`、`anthropic-` 等開頭的名稱，會被 `claude plugin validate` 擋下 | 用自己的前綴 |
| **Skill 的風險** | 第三方 skill 的指示與腳本 | 見第 22.2 節 |

---

## 43. 與前面章節的關係，以及六者放在一起看

| 主題 | 關係 | 來源 |
|---|---|---|
| **Skill 與 MCP（第 18 到 23 節）** | plugin 可同時帶 skill 與 `.mcp.json`；Codex 的 skill 也能宣告 MCP 依賴，Claude 的對應做法是 plugin 打包 | 【本庫】[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §六、本文第 20 節 |
| **Subagent（第 29 到 33 節）** | plugin 裡的 agent 是 subagent 定義；agent 不能自帶 MCP 與 hook，要放在 plugin 層（✅ 本庫） | 【本庫】Claude-Plugin-Internal §五、§十三 |
| **Hook（第 34 到 38 節）** | plugin 的 hook 放在 `hooks/hooks.json`（頂層要有 `"hooks"` 包裝），啟用後依事件自動執行 | 【本庫】Claude-Plugin-Internal §九 |
| **記憶（第 11 到 17 節）** | plugin 根目錄的 `CLAUDE.md` **不會被載入**；常駐的知識要放別處 | 【本庫】Claude-Plugin-Internal §一 |
| **Claude Code 的擴充機制** | skill、MCP、subagent、hook、plugin 的完整比較與放哪裡 | 【本庫】[Claude-Context](Claude-Context.md) §六 |
| **治理** | 並存衝突、`skillOverrides`、managed settings、只允許公司來源 | 【本庫】[Claude-Code-Skills](Claude-Code-Skills.md) |

### 43.1 RAG、Skill、MCP、Subagent、Hook、Plugin：六個名詞，兩種層次

【整理】Plugin **不是第六個同類**，它跟前面五個不在同一個層次：前五個是「內容或能力的種類」，Plugin 是「把它們打包發出去的方式」。

| | **RAG** | **Skill** | **MCP** | **Subagent** | **Hook** | **Plugin** |
|---|---|---|---|---|---|---|
| 回答的問題 | 怎麼找內容 | 怎麼做好 | 怎麼接系統 | 誰來做、在哪個 context 做 | 什麼必須發生或不能發生 | 怎麼打包、安裝與管理 |
| 層次 | 內容的來源 | 內容 | 能力 | 執行者 | 規則 | **容器** |
| 本質 | 檢索做法 | 載入的指示 | 連線協定 | 另一個 agent 實例 | 事件觸發的程式 | 目錄加 manifest |
| 誰決定 | 檢索排序 | 模型 | 模型呼叫 | 主 agent 派工 | 你寫的邏輯 | 你安裝，管理員可強制 |
| 主要風險 | 知識庫汙染、權限外洩 | 第三方指示、機密外露 | 工具描述注入、權限過大 | 摘要失真、成本倍增 | 任意程式碼、外來 repo 設定 | 整包任意程式碼、假冒 marketplace、自動更新 |
| 詳細說明 | 第 24 到 28 節 | 第 18 到 23 節 | 第 18 到 23 節 | 第 29 到 33 節 | 第 34 到 38 節 | 第 39 到 43 節 |

常見的組合（【推論】）：**專案先用單獨的 skill 與 hook；第二個 repo 需要時，把 skill、hook、MCP 設定一起打包成 plugin；全公司要一致時，再放進公司 marketplace 強制啟用。**

---

## 44. Skill 與 CLAUDE.md：一句話差異

![圖：CLAUDE.md 與 Skill 的對照：CLAUDE.md 是常駐的指示，啟動時載入，每次請求都付費，越短越好；Skill 是按需的指示，只有名稱與描述常駐，本文被叫用或描述符合時才進對話；兩者都是放進 context 的文字，是建議，不是強制](figures/agent-skill-claudemd-compare.svg)

前面幾組比較的對象，多半是「不同種類的東西」。CLAUDE.md 與 Skill 不一樣：**兩者都是被模型讀的指示文字**，差別只剩一件事：**什麼時候進 context**。CLAUDE.md 常駐，Skill 按需。

| | **CLAUDE.md** | **Skill** |
|---|---|---|
| 一句話 | **常駐的指示**：永遠要遵守的規則與慣例 | **按需的指示**：有時才需要的流程與知識 |
| 什麼時候進 context | 啟動時就載入，每次請求都在 | 只有名稱與描述常駐；本文被叫用或描述符合時才進對話 |
| 誰決定載入 | 自動（依位置與階層） | 你用 `/名稱` 叫用，或 Claude 依描述比對 |
| 性質 | 建議（Claude 盡量遵守，不保證） | 建議（Claude 讀了再詮釋，結果會變） |
| 成本 | 每次請求都付費，所以越短越好 | 描述常駐，本文用到才付費 |

【本庫】[Claude-Context](Claude-Context.md) §6.1（✅ 官方文件）：「skill、CLAUDE.md、貼進對話的文字，在模型眼中沒有本質差別，差別只在『何時載入』『誰決定』『能不能復用與打包』」；skill 的價值在於延遲載入，不像 CLAUDE.md 每次都付費。§2.3：CLAUDE.md 與 auto memory 都只是放進 context 的文字，Claude 會盡量遵守但不保證。

【官方】搜尋摘要（官方 memory 頁面，**沒有開啟完整頁面**）：CLAUDE.md 與 auto memory 在每次對話開始時載入，Claude 把它們當作 context，不是強制執行的設定；可用 `/context` 確認檔案有沒有載入。

【整理】三個對照軸：

- **常駐與按需**：CLAUDE.md 一直在，Skill 用到才來。
- **規則與流程**：CLAUDE.md 適合放「永遠要遵守」的規則（build 指令、命名慣例）；Skill 適合放「有時才需要」的多步驟流程。
- **範圍與單位**：CLAUDE.md 有階層與範圍（組織、個人、專案、子目錄）；Skill 是可以重用、打包的單位（見第 39 到 43 節）。

---

## 45. 各自怎麼運作與逐項比較

### 45.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 45.2 CLAUDE.md 怎麼運作

![圖：CLAUDE.md 與 Skill 什麼時候進 context：啟動就載入的有 CLAUDE.md 各層、無條件 rules、auto memory 的 MEMORY.md 與 skill 名稱描述；之後才進來的有子目錄 CLAUDE.md、有 paths 的 rules、skill 本文、auto memory 主題檔；compact 後根 CLAUDE.md、無條件 rules、auto memory 與 skill 本文重新注入，子目錄 CLAUDE.md 與有 paths 的 rules 被摘要掉](figures/agent-skill-claudemd-flow.svg)

**位置與載入**（【本庫】[Claude-Context](Claude-Context.md) §4.1，✅ 官方文件在該文件標明的日期）：

| 位置 | 用途 | 載入時機 |
|---|---|---|
| 組織管理的 `CLAUDE.md`（系統層目錄） | 組織規則 | 啟動；無法被 `claudeMdExcludes` 排除 |
| `~/.claude/CLAUDE.md`、`~/.claude/rules/` | 個人，所有專案 | 啟動 |
| `./CLAUDE.md` 或 `./.claude/CLAUDE.md`，以及上層目錄的同名檔 | 專案，團隊共享（進 git） | 啟動 |
| `./.claude/rules/*.md` | 專案規則 | 沒有 `paths:` 就啟動載入；有 `paths:` 則讀到相符檔案時才載入 |
| `./CLAUDE.local.md` | 個人的專案偏好（應加進 `.gitignore`） | 啟動 |
| 子目錄的 `CLAUDE.md` | 局部規則 | Claude 讀寫該目錄的檔案時 |

**要點**（【本庫】Claude-Context §五、§6.2，✅）：

- **各層疊加，不是覆寫**：所有找到的檔案串接進 context；使用者規則與專案規則互不覆寫，衝突時 Claude 可能照任一邊做，所以行為是**不確定**的，不是「後者勝出」。
- **`@path` 匯入不省 context**：被匯入的檔案跟著該 CLAUDE.md 一起載入。
- **官方建議 200 行內**，因為它每次請求都在。
- **對話中途編輯不會立即生效**：要 `/clear`、`/compact` 或重啟才會重載。
- **`/compact` 之後**：根目錄的 CLAUDE.md 與無條件 rules 從磁碟重新注入；子目錄 CLAUDE.md 與有 `paths:` 的 rules 屬於對話歷史，會被一併摘要掉，用到時再載入。要讓規則在壓縮後仍在，就拿掉 `paths:` 或搬進根目錄的 CLAUDE.md。已呼叫的 skill 本文也會重新注入，但有大小上限（每個 5,000 tokens、合計 25,000 tokens，最舊的先丟）。
- **AGENTS.md**：兩者都有時，預設只讀 CLAUDE.md；可在 CLAUDE.md 裡寫 `@AGENTS.md` 匯入（見 Claude-Context §5.3）。
- **Auto memory**：由 Claude 自己寫的筆記，`MEMORY.md` 當索引，啟動時載入前 200 行或 25KB；與 CLAUDE.md **互補、同時存在，共用同一個 context 預算**（Claude-Context §5.2）。它屬於記憶規劃的部分，見第 11 到 17 節（尤其第 13 節與第 14.5 節）。

### 45.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | CLAUDE.md（含 rules） | Skill |
|---|---|---|
| 適合放 | 永遠要遵守的規則、build 與測試指令、命名與風格慣例 | 有時才需要的多步驟流程、領域知識、檢查清單 |
| 載入 | 啟動載入（子目錄與有 `paths:` 的 rules 按需） | 名稱與描述常駐；本文按需 |
| 誰決定 | 位置與階層決定 | 你叫用，或模型依描述 |
| 確定性 | 載入是確定的（有放在對的位置就會載入）；是否照做不確定 | 載入本身就不確定（可能沒觸發）；照做也不確定 |
| 成本 | 每次請求都付費；越長越貴，也越容易被淡化（【第三方】說法，見 47.2） | 描述累加；本文用到才付費 |
| 壓縮後 | 根 CLAUDE.md 與無條件 rules 重新注入 | 本文重新注入，有大小上限 |
| 範圍與階層 | 組織、個人、專案、子目錄 | 個人、專案、plugin、組織 |
| 附帶檔與腳本 | 沒有（可用 `@` 匯入其他檔，但不省 context） | 有，腳本在 context 外執行 |
| 可重用與分發 | 靠複製或進 git | 可打包成 plugin（第 39 到 43 節） |
| 失敗方式 | 寫太長、互相矛盾、被忽略、過時沒更新 | 沒觸發、誤觸發、描述重疊、沒照做 |
| 能否保證行為 | 不能 | 不能 |
| 寫法與除錯 | 寫短句；用 `/context` 看有沒有載入 | 反覆調整描述；腳本可單獨測試 |

### 45.4 其他產品的對照：OpenAI Codex（【本庫】）

Codex 的常駐指示是 `AGENTS.md`（見第 20.1 節的對照表）；本庫 [Claude-Context](Claude-Context.md) §5.3 說明 Claude Code 也可以讀 `AGENTS.md`，與 CLAUDE.md 並存時的預設規則見上。**Codex 的階層、載入順序與大小限制，本庫沒有整理，我也沒有為這份文件搜尋 OpenAI 的官方頁面**，請以官方文件為準。

---

## 46. 怎麼選與搭配

![圖：CLAUDE.md 還是 Skill：依需求選擇：永遠要遵守的慣例與同一慣例錯兩次寫進 CLAUDE.md；有時才需要的多步驟流程與第三次貼同一份流程存成 Skill；只對某些檔案適用的用 rules 加 paths；CLAUDE.md 太長就拆；一定要發生或不能發生用 hook 或權限設定；個人偏好用 CLAUDE.local.md](figures/agent-skill-claudemd-choose.svg)

### 46.1 官方的經驗法則

【本庫】[Claude-Context](Claude-Context.md) §6.4（✅）：

| 觸發情況 | 該加什麼 |
|---|---|
| Claude 同一個慣例或指令錯了兩次 | 寫進 CLAUDE.md |
| 你第三次把同一份流程貼進對話 | 存成 skill |
| 想讓某件事每次都發生，不必開口要求 | 寫成 hook |

重點差異：**CLAUDE.md 每個 session 自動載入，放「永遠要遵守」；skill 按需載入，放參考資料與可觸發的流程。**

### 46.2 CLAUDE.md 太長，怎麼拆（【建議】）

1. **先刪**：每一行問「沒有它，Claude 會做錯嗎？」不會，就刪。【第三方】多篇資料（搜尋摘要）也提到，從程式碼就看得出來的內容（目錄結構、顯而易見的架構）不必寫。
2. **多步驟流程搬到 Skill**：只有部分任務才需要的流程（發版、審查清單、遷移步驟），改成 skill，常駐成本只剩一行描述。
3. **只對某些檔案適用的規則搬到 rules**：`.claude/rules/` 加 `paths:`，讀到相符檔案時才載入；但**壓縮後會被摘要掉**，要長駐的規則就別加 `paths:`。
4. **個人偏好搬到 `CLAUDE.local.md`**，加進 `.gitignore`，不要放進共享的 CLAUDE.md。
5. **一定要發生的搬到 hook 或權限設定**：CLAUDE.md 與 Skill 都只是請求（第 34 到 38 節）。
6. **不要用 `@` 匯入假裝瘦身**：被匯入的檔案照樣載入，不省 context。

### 46.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **CLAUDE.md 寫分工，Skill 寫流程** | CLAUDE.md 用一兩行寫明「什麼情況用哪個 skill」 | 「需求澄清用 `/grill-me`」（本庫 Claude-Code-Skills 的建議，該文件標為推論；CLAUDE.md 與 skill 都只是請求，不保證遵守） |
| **CLAUDE.md＋Hook** | CLAUDE.md 說明規則，hook 擋下違規 | 「不要改 `.env`」寫在 CLAUDE.md，再用 `PreToolUse` hook 或 `permissions.deny` 強制（見第 34 節） |
| **CLAUDE.md＋Rules** | 通用規則放根 CLAUDE.md，局部規則放 rules 或子目錄 | 前端與後端各自的慣例放在各自目錄 |
| **CLAUDE.md＋Auto memory** | 人寫的規則與 Claude 自己記的筆記分開存放，才能分別審核 | 見第 14.3 節與 Claude-Context §5.2 |

### 46.4 選擇時的取捨（【建議】）

- **常駐的東西越少越好**：CLAUDE.md 每次請求都付費，Skill 的描述也是常駐成本，兩者都要精簡。
- **不確定時先放 CLAUDE.md，再搬**：看到它越長、而且多數內容只在特定任務才用，再搬到 Skill。
- **規則要在壓縮後仍在，就放根 CLAUDE.md 或無條件 rules**，不要放子目錄或有 `paths:` 的 rules。
- **別讓 CLAUDE.md 與 Skill 互相矛盾**：兩邊都是 context 裡的指示，沒有仲裁（見本庫 Claude-Code-Skills）。

---

## 47. 常見誤解與風險

### 47.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「寫在 CLAUDE.md 就一定會照做」 | 它是 context，不是強制設定（【官方】搜尋摘要與【本庫】Claude-Context §2.3）；要強制用 hook 或權限設定 |
| 「CLAUDE.md 比 Skill 更有權威」 | 兩者在模型眼中沒有本質差別（Claude-Context §6.1）；官方也沒有說明 skill 本文進入對話時的訊息角色，所以不能斷言誰優先 |
| 「越詳細越好」 | 每次請求都付費；官方建議 200 行內；太長還可能被淡化（見 47.2） |
| 「用 `@` 匯入就不佔 context」 | 被匯入的檔案跟著載入，不省 context |
| 「改了 CLAUDE.md 馬上生效」 | 對話中途編輯不會立即生效，要 `/clear`、`/compact` 或重啟 |
| 「壓縮後所有規則都還在」 | 根 CLAUDE.md 與無條件 rules 會重新注入；子目錄 CLAUDE.md 與有 `paths:` 的 rules 會被摘要掉 |
| 「專案有 AGENTS.md，Claude 一定會讀」 | 兩者都有時預設只讀 CLAUDE.md；`CLAUDE.local.md` 也算「有 CLAUDE.md」（Claude-Context §5.3） |
| 「Skill 與 CLAUDE.md 擇一」 | 解決不同問題，常搭配（第 46.3 節） |

### 47.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **每次都付費** | CLAUDE.md、無條件 rules 與 auto memory 索引每次請求都在 | 精簡；流程搬到 skill |
| **太長被淡化** | 【第三方】多篇部落格（搜尋摘要）說，過長的 CLAUDE.md 會讓指示較不可靠地被遵守；各家建議的行數不一，官方的建議是 200 行內 | 刪到只剩「沒有就會做錯」的內容 |
| **互相矛盾** | 各層疊加、不覆寫，衝突時行為不確定（Claude-Context §5.1）；Skill 與 CLAUDE.md 之間也沒有仲裁 | 定期整理；分工寫清楚 |
| **過時沒人維護** | 人寫的規則最可信，但更新慢（第 14.1 節的「人寫」） | 放進 git，有人審查；用 `/context` 檢查實際載入的內容 |
| **外來 repo 的 CLAUDE.md** | 【推論】repo 內的 CLAUDE.md 與 rules 會被載入 context，是注入面：它可以寫任何指示 | 打開不熟的 repo 前先看它的 CLAUDE.md 與 `.claude/` |
| **機密與個人資料** | 【推論】CLAUDE.md 每次請求都送出，也常進 git | 不放金鑰、token；個人偏好放 `CLAUDE.local.md` |
| **壓縮後規則消失** | 子目錄與有 `paths:` 的規則被摘要掉（✅ 本庫） | 長駐的規則放根 CLAUDE.md |
| **Skill 的風險** | 第三方 skill 的指示與腳本 | 見第 22.2 節 |

---

## 48. 與前面章節的關係，以及七者放在一起看

| 主題 | 關係 | 來源 |
|---|---|---|
| **記憶規劃（第 11 到 17 節）** | CLAUDE.md 是「人寫」的長期記憶（規則與知識）；auto memory 是 Claude 自己寫的；兩者分來源存放才能分別審核 | 本文第 14.1、14.3 節、【本庫】Claude-Context §五 |
| **Skill 與 Subagent（第 29 到 33 節）** | Subagent 會有 CLAUDE.md 階層（Explore、Plan 除外），沒有主對話歷史 | 【本庫】Claude-Context §5.6 |
| **Skill 與 Hook（第 34 到 38 節）** | CLAUDE.md 與 Skill 都只是請求；強制要靠 hook 或權限設定 | 【本庫】Claude-Context §2.3、§6.4 |
| **Plugin（第 39 到 43 節）** | plugin 根目錄的 `CLAUDE.md` **不會被載入**；常駐的知識要放別處 | 【本庫】Claude-Plugin-Internal §一 |
| **Claude Code 的擴充機制** | CLAUDE.md、skill、MCP、subagent、hook、plugin 的完整比較與放哪裡 | 【本庫】[Claude-Context](Claude-Context.md) §六 |

### 48.1 RAG、Skill、MCP、Subagent、Hook、Plugin、CLAUDE.md：依「何時進 context」排

【整理】把前面各組放在同一張表，這次以「什麼時候、怎麼進 context」為主軸：

| | 什麼時候進 context | 能否保證行為 | 詳細說明 |
|---|---|---|---|
| **CLAUDE.md** | 啟動就載入，常駐 | 不能 | 第 44 到 48 節 |
| **Skill** | 名稱與描述常駐；本文按需 | 不能 | 第 18 到 23 節 |
| **MCP** | 工具名稱常駐，完整 schema 延後；呼叫結果進 context | 工具行為確定，是否呼叫不確定 | 第 18 到 23 節 |
| **RAG** | 查詢時取回的片段進 context | 不能 | 第 24 到 28 節 |
| **Subagent** | 在獨立 context，只有摘要回來 | 不能 | 第 29 到 33 節 |
| **Hook** | 在 context 外執行；輸出才進來 | 在可阻擋事件上可以 | 第 34 到 38 節 |
| **Plugin** | 打包層，本身不另佔 context（【推論】）；裡面的元件各自遵守原本規則 | 取決於包了什麼 | 第 39 到 43 節 |

常見的組合（【推論】）：**CLAUDE.md 放永遠要遵守的規則與分工，Skill 放按需的流程；一定要發生的交給 hook 與權限設定；多個 repo 要共用時，把 skill、hook、MCP 一起打包成 plugin。**

---

## 49. Skill 與 Memory：一句話差異

![圖：Skill 與 Memory 的對照：Skill 是做法，人寫，名稱與描述常駐、本文按需，可進 git 與打包；Memory 是記得什麼，Claude 自己寫，MEMORY.md 索引常駐、主題檔按需，存在本機、會隨使用增長也會記錯；兩者載入方式很像，差別在誰寫、寫什麼、怎麼更新](figures/agent-skill-memory-compare.svg)

這一組的特別之處：**載入方式其實很像**。Skill 是「描述常駐、本文按需」，Claude Code 的 auto memory 是「`MEMORY.md` 索引常駐、主題檔按需」。所以差別不在怎麼載入，而在**誰寫、寫什麼、怎麼更新**。

| | **Skill** | **Memory（以 Claude Code 的 auto memory 為例）** |
|---|---|---|
| 一句話 | **做法**：怎麼做這類事 | **記得什麼**：偏好、慣例、專案心得 |
| 記憶類型（第 12.2 節） | 程序性 | 語意與情節 |
| 誰寫 | 人（或審過的人） | Claude 自己 |
| 載入 | 名稱與描述常駐；本文用到才載入 | `MEMORY.md` 索引常駐（前 200 行或 25KB）；主題檔按需讀取 |
| 怎麼更新 | 人改檔案，可 diff、可審核 | Claude 在對話中寫入；你也可以直接編輯或刪除 |
| 範圍 | 可複製、進 git、打包成 plugin | 存在本機，不跨機器 |
| 會不會自己增長 | 不會（除非有人改） | 會，隨使用累積 |

【本庫】第 12.2 節已把 Skill 歸為**程序性記憶**（怎麼做）；[Claude-Context](Claude-Context.md) §4.2（✅ 官方文件）說明 auto memory 是 Claude 自己寫的筆記，`MEMORY.md` 當索引，主題檔需要時才讀，存在 `~/.claude/projects/<project>/memory/`，本機，不跨機器。

【官方】搜尋摘要（官方 Claude Code memory 頁面，**沒有開啟完整頁面**）：有兩套互補的記憶機制，CLAUDE.md 是你寫的指示，auto memory 讓 Claude 從你的糾正中累積筆記；Skill 是另一套機制（見第 18 節以後）。我**沒有找到官方對「什麼放 memory、什麼放 skill」的選擇規則**，下面的判斷是我的整理與建議。

【整理】三個對照軸：

- **做法與記得什麼**：Skill 回答「這類事怎麼做」；Memory 回答「我知道你什麼、這個專案有什麼」。
- **誰寫與誰審**：Skill 由人寫，改動可審核；Memory 由 Claude 寫，錯了不一定有人看到。
- **可攜與本機**：Skill 是檔案，可以分享與打包（第 39 到 43 節）；auto memory 在本機，不隨 repo 走。

---

## 50. 各自怎麼運作與逐項比較

### 50.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 50.2 Memory 怎麼運作

**Claude Code 的 auto memory**（【本庫】[Claude-Context](Claude-Context.md) §4.2、§5.2、§5.4，✅ 官方文件在該文件標明的日期）：

```text
~/.claude/projects/<project>/memory/
├── MEMORY.md          # 索引，啟動時載入前 200 行或 25KB
├── user_role.md       # 主題檔，不在啟動時載入，需要時才讀
└── feedback_testing.md
```

- `<project>` 取自 **git repo**：同一個 repo 的所有 worktree 與子目錄共用一份。
- **機器本機**：不會跨機器、跨雲端環境共享。
- **開關**：`/memory` 裡切換，或設定 `autoMemoryEnabled`；位置可用 `autoMemoryDirectory` 改。
- **你可以直接編輯或刪除**這些 markdown 檔；看到 "Saved N memories" 就是 Claude 在寫這個資料夾。
- **與 CLAUDE.md 互補，共用同一個 context 預算**（見第 44 到 48 節）。
- **`/compact` 之後**從磁碟重新注入，不會被摘要掉。
- **不載入 subagent**（`fork` 例外）：subagent 要靠任務訊息或共用檔案拿到資訊（見第 30.2 節）。
- **啟動時只載入索引的前 200 行或 25KB**（本庫；搜尋摘要中的一篇第三方文章也提到前 200 行）；搜尋摘要提到可用 `autoMemoryEnabled` 設定或環境變數關閉。

**API 的 memory tool**（【官方】搜尋摘要，**沒有開啟完整頁面**）：

- **client-side**：記憶完全在你的應用程式裡；`/memories` 只是一個前綴，由你的程式對應到實際儲存（例如每個使用者一個目錄，或資料庫裡的 key）。
- **操作**：Claude 在 `/memories` 下建立、讀取、更新、刪除檔案；不同頁面對操作清單的寫法不一（有的列出 rename），我沒有確認各指令的參數。
- **安全**：所有操作限制在 `/memories` 內；處理器要檢查並正規化路徑，不能讓模型刪除 `/memories` 根目錄。
- **狀態**：我查到的資料之間**有出入**（有的說正式推出、不需要 beta 標頭，舊版文件寫 beta），見第 104.2 節；以現行官方文件為準。

### 50.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Skill | Memory（auto memory／memory tool） |
|---|---|---|
| 解決什麼 | 做法不一致、每次都要重講流程 | 每次對話都要重新告訴 Claude 同樣的偏好與背景 |
| 內容 | 步驟、檢查清單、領域知識 | 偏好、慣例、專案心得、做過什麼 |
| 誰寫 | 人（可能是第三方） | Claude（或你的應用程式） |
| 載入 | 描述常駐；本文按需 | 索引常駐；主題檔按需（auto memory） |
| 更新 | 人改檔案；可 diff | 對話中自動寫；也可手改 |
| 範圍與分享 | 進 git、打包成 plugin | 本機；memory tool 由你的應用程式決定 |
| 壓縮後 | 本文重新注入，有大小上限 | 從磁碟重新注入 |
| Subagent | 可預載到 subagent | 不載入 subagent（`fork` 例外） |
| context 成本 | 描述累加；本文用到才付費 | 索引每次都在；超過上限的部分不載入 |
| 失敗方式 | 沒觸發、誤觸發、沒照做 | 記錯、過時、雜訊、被注入、索引塞滿 |
| 安全面 | 第三方指示與腳本（第 22.2 節） | **寫入是攻擊面**（第 16 節：記憶注入） |
| 可審核性 | 檔案，可 diff；版本明確 | 檔案可檢視，但是誰在何時為何寫的，不一定有紀錄 |
| 能否保證行為 | 不能 | 不能 |

### 50.4 其他產品的對照

本庫沒有整理 Codex 的記憶機制，我也沒有為這份文件搜尋 OpenAI 的官方頁面，**這裡不做 Codex 對照**；請以官方文件為準。

---

## 51. 怎麼選與搭配

![圖：Memory 還是 Skill：依需求選擇：偏好與慣例用 Memory；多步驟流程用 Skill；做過什麼用 Memory 或工作紀錄；反覆出現的記憶整理成 Skill；給團隊用 Skill 或 plugin；永遠遵守的規則用 CLAUDE.md；自己開發的 agent 用 memory tool；不可信來源不要直接寫入記憶](figures/agent-skill-memory-choose.svg)

### 51.1 先問三個問題（【建議】）

| 問題 | 傾向 |
|---|---|
| 這是「怎麼做」，還是「記得什麼」？ | 怎麼做 → Skill；記得什麼 → Memory |
| 要不要給別人（團隊、其他 repo）用？ | 要 → Skill（進 git）或 plugin；auto memory 在本機，不共享 |
| 這份內容錯了的代價，要不要有人審？ | 要 → Skill 或 CLAUDE.md（人寫、可 diff）；可以容忍 → Memory |

### 51.2 記憶畢業成 Skill（【建議】，沒有實測）

![圖：從記憶到 Skill：做法先留在記憶；同一件事反覆出現；判斷要不要穩定、可審核、可分享；是的話人審；整理成 Skill；刪掉記憶裡對應條目；之後靠描述載入，可進 git 與打包](figures/agent-skill-memory-flow.svg)

做法一開始常是 Claude 從你的糾正裡學到的，先留在記憶裡很自然。當**同一件事反覆出現、每次都要取用**，而且需要穩定、可審核、可分享時，就值得整理成 skill：

1. **人審**：內容正確嗎？適用範圍是什麼？（記憶可能記錯，也可能被注入，見第 16 節。）
2. **整理成 skill**：寫描述（決定何時載入）、步驟、適用範圍。
3. **刪掉記憶裡對應的條目**：避免兩份互相矛盾；【推論】兩邊都是 context 裡的指示，沒有仲裁。
4. **之後靠 skill 載入**；需要分享就進 git 或打包成 plugin。

不需要穩定或分享的，就留在記憶，並定期檢視是否過時（第 14.4 節）。

### 51.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Skill 寫做法，Memory 記個人偏好** | skill 是通用流程；偏好放記憶，不改 skill | 發版流程是 skill；「我偏好 squash merge」是記憶 |
| **CLAUDE.md 寫規則，Memory 記心得** | 人寫的規則與 Claude 自己記的筆記分開，才能分別審核（第 14.3 節） | 第 44 到 48 節 |
| **Memory 提案，人審核後進 Skill 或 CLAUDE.md** | 把記憶當成候選來源，不直接當規範 | 見 51.2 |
| **API memory tool＋Skill** | 自己開發的 agent：memory tool 存跨 session 狀態，skill 放流程 | 客服 agent：skill 寫處理流程，memory 存這位客戶的偏好 |

### 51.4 選擇時的取捨（【建議】）

- **別把「做法」只放記憶**：它不好審核、不能分享，也可能被之後的寫入蓋掉。
- **別把「個人偏好」寫進共享的 skill**：偏好是個人的，放記憶或 `CLAUDE.local.md`。
- **記憶要定期整理**：刪過時的、合併重複的、把穩定的升級；索引有上限，塞滿就載不完（第 50.2 節）。
- **來源不可信的內容不要直接寫入記憶**：工具輸出與網頁可能夾帶注入，寫入前要審核或只存摘要（第 16 節）。

---

## 52. 常見誤解與風險

### 52.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「有 Memory，模型就學會了」 | 記憶是存在模型外面、用時再放回 context 的文字，不改模型權重（見第 11 節、第 12.2 節 Reflexion 的說明） |
| 「Memory 會跨機器同步」 | auto memory 在機器本機，不跨機器、跨雲端環境（✅ 本庫） |
| 「Subagent 看得到主對話的 memory」 | 不載入 subagent（`fork` 例外）；要靠任務訊息或共用檔案 |
| 「寫進記憶就一定會被取用」 | `MEMORY.md` 只有前 200 行或 25KB 在啟動時載入，主題檔要 Claude 判斷需要才讀 |
| 「Skill 會從使用中自己學」 | 【推論】Skill 是檔案，不會自動改；要改得有人改（或明確請 Claude 改，再由人審） |
| 「有了 Memory 就不需要 Skill」 | 解決不同問題：記得什麼與怎麼做；常搭配（第 51.3 節） |
| 「記越多越好」 | 索引有上限；過時與雜訊會被一再取用，比沒有記憶更糟（第 16 節） |
| 「記憶與 CLAUDE.md 是同一個東西」 | 人寫與 Claude 寫，互補、共用預算（Claude-Context §5.2） |

### 52.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **記憶被汙染或注入** | 【論文】第 16 節的 MINJA 描述不需要直接寫入權限就能讓惡意紀錄進入記憶庫（搜尋摘要，條件未核對） | 寫入當成有權限的動作；來源不可信的不直接寫；定期檢視 |
| **記錯、過時被一再取用** | 記憶是 agent 自己寫的，沒有人審就沒有校正 | 附來源、日期、適用範圍（第 14.1 節）；定期整理 |
| **機密寫進記憶** | 【推論】Claude 可能把你貼進對話的 token 或個資記下來 | 不要把機密貼進對話；定期檢視記憶檔；必要時關閉 auto memory |
| **跨專案或跨 worktree 共用** | auto memory 依 git repo 共用，同一個 repo 的所有 worktree 與子目錄共用一份（✅ 本庫） | 知道它的範圍；敏感專案另外處理 |
| **索引塞滿** | 超過上限的部分啟動時不載入（✅ 本庫） | 定期整理，保持索引精簡 |
| **memory tool 的路徑穿越** | 【官方】搜尋摘要：處理器必須檢查並正規化路徑，並限制在 `/memories` 內 | 你的應用程式驗證路徑；不要讓模型能刪根目錄 |
| **記憶與 Skill 互相矛盾** | 【推論】兩邊都是 context 裡的指示，沒有仲裁 | 升級成 skill 後刪掉記憶條目（第 51.2 節） |
| **Skill 的風險** | 第三方 skill 的指示與腳本 | 見第 22.2 節 |

---

## 53. 與前面章節的關係，以及八者放在一起看

| 主題 | 關係 | 來源 |
|---|---|---|
| **記憶規劃（第 11 到 17 節）** | 本節是它的延伸：第 12.2 節把 Skill 歸為程序性記憶；第 14 節講寫入、取用與更新；第 16 節講記憶注入 | 本文 |
| **CLAUDE.md（第 44 到 48 節）** | CLAUDE.md 是人寫的規則，auto memory 是 Claude 寫的筆記；兩者互補、共用預算 | 【本庫】Claude-Context §5.2 |
| **Subagent（第 29 到 33 節）** | Subagent 不載入主對話的 auto memory（`fork` 例外） | 【本庫】Claude-Context §5.6 |
| **RAG（第 24 到 28 節）** | 記憶放在向量索引時，就是 RAG 取用記憶的一種做法（第 13 節） | 本文第 13 節 |
| **Plugin（第 39 到 43 節）** | Skill 可以打包分發；auto memory 在本機，不隨 plugin 走 | 【本庫】Claude-Context §4.2、Claude-Plugin-Internal |

### 53.1 RAG、Skill、MCP、Subagent、Hook、Plugin、CLAUDE.md、Memory：誰寫、何時進 context

【整理】把前面各組放在同一張表，這次加上「誰寫或誰提供」：

| | 誰寫或誰提供 | 什麼時候進 context | 能否保證行為 | 詳細說明 |
|---|---|---|---|---|
| **CLAUDE.md** | 你 | 啟動就載入，常駐 | 不能 | 第 44 到 48 節 |
| **Skill** | 人（可能是第三方） | 名稱與描述常駐；本文按需 | 不能 | 第 18 到 23 節 |
| **Memory** | Claude（auto memory）或你的應用程式（memory tool） | 索引常駐；主題檔按需 | 不能 | 第 49 到 53 節 |
| **MCP** | server 的提供者 | 工具名稱常駐，完整 schema 延後；呼叫結果進 context | 工具行為確定，是否呼叫不確定 | 第 18 到 23 節 |
| **RAG** | 知識庫與索引的維護者 | 查詢時取回的片段進 context | 不能 | 第 24 到 28 節 |
| **Subagent** | 你或 plugin 定義 | 在獨立 context，只有摘要回來 | 不能 | 第 29 到 33 節 |
| **Hook** | 你 | 在 context 外執行；輸出才進來 | 在可阻擋事件上可以 | 第 34 到 38 節 |
| **Plugin** | 作者 | 打包層，本身不另佔 context（【推論】） | 取決於包了什麼 | 第 39 到 43 節 |

常見的組合（【推論】）：**CLAUDE.md 與 Skill 由人寫、可審核；Memory 讓 Claude 累積個人與專案心得；穩定的做法從記憶畢業成 Skill；一定要發生的交給 hook；多個 repo 共用時打包成 plugin。**

---

## 54. Skill 與 Workflow：一句話差異

![圖：Skill 與 Workflow 的對照：Skill 是指示，Claude 讀進同一個 context 後逐輪決定下一步，路徑與結果每次可能不同，控制權在模型；Workflow 是 Claude 寫的 JavaScript 腳本，由 runtime 在背景執行，腳本決定下一步與派哪些 subagent，中間結果存在腳本變數，規模可到數十到數百個 agent，控制權在程式碼；差別在誰決定下一步](figures/agent-skill-workflow-compare.svg)

這一組最容易搞混的地方：**兩個都可以「存成一個 `/名稱` 指令」，看起來很像**，但本質不同。【官方】Claude Code 的 workflows 頁面（本次有開啟，經抓取工具摘要）用一句話區分：Skill 是 Claude 照著做的**指示**（instructions Claude follows），workflow 是 runtime 執行的**腳本**（a script the runtime executes）。

| | **Skill** | **Workflow（Claude Code 的 Dynamic Workflow）** |
|---|---|---|
| 一句話 | **指示**：Claude 讀了之後怎麼做 | **控制流**：腳本決定誰做、做什麼、何時結束 |
| 本質 | 內容（markdown 指示、附帶檔） | 程式碼（JavaScript 腳本） |
| 誰決定下一步 | Claude，逐輪決定 | 腳本；runtime 照腳本執行 |
| 在哪裡跑 | 你的 session，同一個 context | 背景，由 runtime 執行；session 仍可使用 |
| 中間結果放哪 | 在 context 裡 | 腳本變數；只有最後結果回到 session |
| 規模 | 一個 session 內的一串動作 | 數十到數百個 agent（預設同時最多 16 個；單次最多 1,000 次 agent 呼叫） |
| 結果是否穩定 | 每次可能不同（模型詮釋） | 流程固定；每個 agent 內部仍是模型，所以結果不保證相同（【推論】） |
| 存放與叫用 | `SKILL.md`；描述比對或 `/名稱` | 腳本；存成指令後用 `/名稱`（見第 55.2 節） |

【整理】三個對照軸：

- **誰決定下一步**：Skill 是模型詮釋指示；Workflow 是程式碼決定流程。這是最核心的差別。
- **規模與中間結果**：Skill 的每一步都在同一個 context 裡累積；Workflow 的中間結果留在腳本變數，不灌進你的對話。
- 「**workflow**」這個字有好幾種意思，下表先分清楚，避免把不同東西當成同一個：

| 說法 | 指什麼 | 本文怎麼處理 |
|---|---|---|
| **Claude Code 的 Dynamic Workflow** | Claude 寫的 JavaScript 腳本，協調多個 subagent | **本節以後的主角** |
| **Anthropic 說的 workflow（相對於 agent）** | 由預先定義的程式碼路徑編排 LLM 與工具（五種模式） | 第 8.1 節；本節只簡述 |
| **n8n、LangGraph 這類框架的 workflow／graph** | 視覺化節點流程，或狀態、節點、邊組成的圖 | 見 [AI-Agent-Frameworks](AI-Agent-Frameworks.md)；本節不展開 |
| **Worktree** | git 的功能，檔案隔離；**不是** workflow | [Claude-Agent](Claude-Agent.md) §2 的釐清框 |

【推論】這幾種的共同點是「流程由事先定義的程式碼或設定決定，而不是模型每一步自己決定」；差別在於寫成什麼形式、由誰執行、規模多大。

---

## 55. 各自怎麼運作與逐項比較

### 55.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 55.2 Dynamic Workflow 怎麼運作

![圖：Dynamic Workflow 的執行順序：你描述任務；Claude 寫 JavaScript 腳本；確認提示依權限模式而定；runtime 在背景執行腳本；腳本派出多個 subagent，中間結果存在腳本變數；彙整成一個結果回到 session；可存成指令之後用斜線加名稱叫用](figures/agent-skill-workflow-flow.svg)

以下【官方】內容取自 Claude Code 的 workflows 頁面（本次有開啟，經抓取工具摘要，**不是逐字核對**）；本庫的整理見 [Claude-Code-CLI](Claude-Code-CLI.md)、[Claude-Agent](Claude-Agent.md) §1.4、[Claude-Context](Claude-Context.md) §6.2。

- **定義**：「A dynamic workflow is a JavaScript script that orchestrates many subagents at once. Claude writes the script for the task you describe, and a runtime executes it in the background while your session stays responsive.」
- **啟動方式**：
  - 內建的 `/deep-research <問題>`（需要 WebSearch 工具）。
  - 在提示裡帶 `ultracode` 關鍵字，或說「use a workflow」「run a workflow」。
  - `/effort ultracode`：整個 session 自動規劃 workflow。
  - 關鍵字**不會**從 `-p`、非人類輸入的 SDK、排程任務、webhook 或轉述的 PR 留言觸發。
- **確認提示（依權限模式）**：Auto 模式只在第一次問；預設與 accept edits 模式每次問（除非選了「Yes, and don't ask again」）；**Bypass 模式不問**；`claude -p` 與 Agent SDK 不會出現 Claude Code 的提示，但權限規則仍適用於 `Workflow` 呼叫。提示可選「View raw script」先看腳本（`Ctrl+G` 可在編輯器開啟）。
- **規模**：預設同時最多 16 個 agent（CPU 少時更少；可用 `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` 調整，需 v2.1.269 以上）；單次執行最多 1,000 次 `agent()` 呼叫。
- **執行中的控制**：`/workflows` 進度檢視器可暫停／恢復（`p`）、停止（`x`）、重啟單一 agent（`r`）、把腳本存成指令（`s`）。
- **儲存與重用**：存到專案的 `.claude/workflows/` 或個人的 `~/.claude/workflows/`，之後用 `/<名稱>` 叫用；同名時專案的優先；腳本可讀全域的 `args` 取得參數；plugin 根目錄的 `workflows/` 也可放腳本，會加上命名空間（例如 `/acme-tools:release-audit`）。
- **失敗與恢復**：agent 輸出停滯會自動重啟（最多五次）；失敗的 agent 重跑時，它之後啟動的 agent 也會重跑；已完成的 agent 在重新啟動同一個腳本時回傳已存的結果；離開 session 不會自己繼續，要重新啟動；找不到已存結果時會失敗並顯示 `nothing to resume`。
- **隔離**：腳本跑在對話之外，**腳本本身沒有直接的檔案系統或 shell 存取**；agent 才有，並依一般的權限規則與 sandbox。執行中**不接受使用者輸入**。
- **可用性**：付費方案、Anthropic API、Amazon Bedrock、Google Cloud 的 Agent Platform 與 Microsoft Foundry 可用；Pro 要在 `/config` 開啟；管理者可用受管設定 `disableWorkflows`（或環境變數 `CLAUDE_CODE_DISABLE_WORKFLOWS=1`）停用。
- **狀態**：頁面本身沒有標 beta 或正式；我查到的搜尋摘要**互相不一致**（官方部落格稱正式推出、第三方文章稱研究預覽、更新日誌標 beta），見第 104.10 節。【未驗證】

【本庫】Claude-Agent §1.4 與 Claude-Code-CLI 另有「`/batch`」「worktree」等相關整理；`/batch` 與 workflow 的差別（5 到 30 個單元的機械式改動，各自開 PR）見 Claude-Agent §1.4。

### 55.3 通用的 workflow：簡述

【官方】Anthropic 把 workflow 定義為「由預先定義的程式碼路徑編排 LLM 與工具」，相對於「模型自己動態決定流程與工具」的 agent，並列出五種模式：提示詞串接、分流、並行、orchestrator-workers、evaluator-optimizer（第 8.1 節）。Claude Code 的 Dynamic Workflow 屬於這個大類中的一種做法：**流程寫成腳本，由 runtime 執行**，只是規模放大到數十到數百個 subagent，而且腳本是 Claude 當場寫的（【推論】）。

圖與狀態機（LangGraph 一類，第 8.3 節）與視覺化的 n8n 流程，是同一個方向的不同載體，見 [AI-Agent-Frameworks](AI-Agent-Frameworks.md)；它們的差別不在這一節展開。

### 55.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Skill | Dynamic Workflow |
|---|---|---|
| 解決什麼 | 做法不一致、每次都要重講流程 | 工作太大、要平行、要固定的流程，一個 session 的 context 裝不下 |
| 內容 | 步驟、檢查清單、領域知識 | 控制流程式碼：迴圈、平行、分階段、彙整 |
| 誰決定下一步 | Claude | 腳本 |
| 中間結果 | 在 context 裡累積 | 腳本變數；不進你的 context |
| 對主 context | 增加（`/compact` 時本文會被摘要） | 只增加最後結果；腳本在 context 之外 |
| 規模 | 單一 session | 數十到數百個 agent |
| 平行 | 不能 | 可以（預設同時最多 16 個） |
| 人的介入 | 隨時可以對話 | 啟動前確認；**執行中不接受輸入**；可暫停、停止 |
| 結果是否穩定 | 每次可能不同 | 流程固定；agent 內部仍會變動 |
| 成本 | 本文 token；描述常駐 | 每個 agent 都是獨立的一串呼叫；總量可能大很多 |
| 失敗方式 | 沒觸發、誤觸發、沒照做 | 腳本寫錯、agent 停滯或失敗、成本失控、結果被彙整時洗白 |
| 重用 | 檔案，可進版本控制，可打包成 plugin | 腳本，可存成指令，可放進 plugin 的 `workflows/` |
| 可審核性 | 檔案，可 diff | 腳本是程式碼，可在執行前檢視原始腳本；執行中各 agent 的細節要靠 `/workflows` 查看 |
| 能否保證行為 | 不能 | 流程可以固定；agent 的行為不保證，要保證用 hook 或權限設定 |

### 55.5 其他產品的對照：OpenAI Codex（【本庫】）

本庫 [CodeX-Agent](CodeX-Agent.md) 說明 Codex **沒有內建對應 Claude Workflows 的功能**：腳本編排大量 agent 的需求，要自己寫 `codex exec` 腳本，或用 Agents SDK。我沒有為這份文件搜尋 OpenAI 的官方頁面，**這裡只引用本庫已有的整理**。

---

## 56. 怎麼選與搭配

![圖：Skill 還是 Workflow：依需求選擇：需要判斷、流程不固定、規模不大用 Skill；同一個流程要每次照同樣步驟跑，先把 Skill 寫清楚，要更穩把固定部分交給腳本或 hook；掃描或稽核大量檔案用 Workflow；多來源查證的研究用內建的 deep-research；重複使用的大規模流程存成指令；每個 agent 要照同一份做法，Workflow 搭配 Skill；只有幾個小任務不要用 Workflow；需要邊做邊討論用一般對話與 Skill](figures/agent-skill-workflow-choose.svg)

### 56.1 先問三個問題（【建議】）

| 問題 | 傾向 |
|---|---|
| 流程每次都該一樣，還是要靠判斷？ | 要靠判斷 → Skill；每次都該一樣、又要處理很多單位 → Workflow |
| 規模多大？ | 一個 session 做得完 → Skill；要掃幾十個以上的單位（檔案、端點、來源）→ Workflow |
| 中途需要你參與嗎？ | 需要 → 一般對話與 Skill（workflow 執行中不接受輸入）；不需要 → Workflow |

### 56.2 什麼時候一份 Skill 不夠，要升級成 Workflow（【建議】，沒有實測）

出現下列情況，就值得考慮：

- **單位太多**：要對幾十個以上的檔案、端點或來源做同樣的事，一個 session 的 context 會被中間結果灌滿。
- **不能漏**：要的是「每個單位都跑到」，而不是「Claude 覺得夠了就停」；由腳本迴圈控制，比靠指示可靠。（【推論】）
- **要重跑、要恢復**：失敗的部分要能重跑，已完成的不用重做（見第 55.2 節的失敗與恢復）。
- **彙整方式要固定**：每次都用同樣的方式合併結果。

反過來，**需要判斷、規模小、或要邊做邊討論**的，留在 Skill；為了「看起來更自動化」就用 workflow，成本與複雜度通常不划算。

### 56.3 搭配方式

| 組合 | 做法 | 例子（示意，不是本庫已有的實作） |
|---|---|---|
| **Skill 寫做法，Workflow 負責大規模執行** | 每個 agent 的提示帶同一份做法；腳本管流程與彙整（【推論】，沒有實測） | 「審查標準」寫成 skill；workflow 對每個端點派一個 agent，照同一份標準審 |
| **Workflow 存成指令後打包** | 腳本放進 plugin 的 `workflows/`，加上命名空間（【官方】） | 團隊共用的稽核流程，用 `/plugin:名稱` 叫用（第 39 到 43 節） |
| **Workflow＋權限與 hook** | agent 依一般的權限規則與 sandbox（【官方】）；hook 是否對 workflow 內的 agent 觸發，**我沒有查到**（【未驗證】） | 要擋危險指令，先在小範圍確認 hook 有效再放大 |
| **Skill 啟動多個 Subagent，再升級成 Workflow** | 規模從幾個長到幾十個時，把派工寫進腳本 | 見第 31.1 節 |

### 56.4 選擇時的取捨（【建議】）

- **先從 Skill 開始**：Anthropic 的建議是從簡單開始，需要時才增加複雜度（【官方】，第 8.1 節）。
- **規模與成本一起考慮**：多 agent 會把 token 用量放大（第 57.2 節）。
- **不要用 workflow 取代判斷**：需要在中途改方向的工作，不適合不接受輸入的流程。
- **腳本是程式碼**：存下來重用之前，像審 hook 或 plugin 那樣審一遍（第 57.2 節）。

---

## 57. 常見誤解與風險

### 57.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「存成 `/名稱` 的 workflow 就是 skill」 | 看起來像，本質不同：skill 是指示，workflow 是腳本；叫用方式相似不代表機制相同（第 54 節） |
| 「Workflow 比 Skill 高級，應該都用 workflow」 | 解決不同問題；小任務與需要判斷的工作用 Skill 更合適（第 56.2 節） |
| 「Workflow 裡的 agent 會互相討論」 | 【本庫】Claude-Agent §1.4：工作者彼此不互通；要協作討論是 agent teams 的情境 |
| 「Workflow 就是 worktree」 | 兩者層次不同：workflow 是協調層，worktree 是 git 的檔案隔離（Claude-Agent §2 釐清框） |
| 「Workflow 的 agent 一定各自在獨立的 worktree」 | 【本庫】兩處整理不一致（一處寫各 agent 可選 worktree、一處寫檔案隔離為無）；官方 workflows 頁面沒有把它當作功能說明。**不要假設有隔離**（【未驗證】） |
| 「流程固定，所以結果每次一樣」 | 流程由腳本固定，但每個 agent 內部仍是模型，輸出不保證相同（【推論】） |
| 「確認提示等於有人把關」 | 提示只在部分模式出現：Bypass、`-p`、Agent SDK 不問；Auto 模式只問第一次（第 55.2 節） |
| 「n8n 的 workflow 與 Claude Code 的 workflow 是同一種」 | 不同產品、不同載體；共同點只是流程由事先定義的東西決定（第 54 節的名詞表） |

### 57.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **成本倍增** | 【官方】一次執行可能用掉「meaningfully more tokens」，並計入方案用量與速率限制；超過 25 個 agent 或預估超過 150 萬 token 時會出現「Large workflow」提醒（只是提醒，不會暫停）。Anthropic 描述自家多 agent 系統時提到約 4 到 15 倍 token（【官方】搜尋摘要，條件未核對，見第 31.2 節）；這兩組數字**不能直接互換** | 先在小範圍試跑；留意 ultracode 會讓每個任務都用 workflow，更快碰到用量上限 |
| **不問就開跑** | Bypass 模式不問；`-p` 與 Agent SDK 沒有 Claude Code 的提示 | 重要的環境不要用 Bypass；用權限規則（`Workflow` 的 allow 規則）明確控管 |
| **腳本是程式碼** | 重用、分享或打包的腳本，內容由誰寫、改過什麼，要審 | 執行前用「View raw script」檢視；進版本控制；打包時像審 plugin（第 42 節） |
| **平行 agent 互相覆蓋** | 沒有可靠的隔離時，多個 agent 改同一批檔案會衝突（【推論】） | 把工作切成不重疊的單位；需要隔離時自己確認 worktree 設定 |
| **彙整時洗白** | 中間結果在腳本變數，你只看到最後的報告；某個 agent 錯了，不一定看得出來（【推論】） | 用 `/workflows` 抽查個別 agent；要求報告附來源與可查驗的證據 |
| **失敗與中斷** | 停滯會自動重啟，失敗的 agent 重跑時它之後的 agent 也會重跑；離開 session 不會自己繼續 | 長任務先確認可恢復；了解 `nothing to resume` 的情況 |
| **提示注入** | agent 讀外部內容（網頁、檔案）時，可能被夾帶的指示影響；規模越大，接觸面越大（【推論】） | 沿用第 22.2 節與第 16 節的做法：不可信來源不直接當指示；高風險動作要核准 |
| **管理與可用性** | 管理者可停用；Pro 要手動開啟 | 先確認環境是否允許（第 55.2 節） |

---

## 58. 與前面章節的關係，以及九者放在一起看

| 主題 | 關係 | 來源 |
|---|---|---|
| **工作流程與 agent 的區分（第 8.1 節）** | Workflow 是這個大類中的一種做法：流程寫成腳本，由 runtime 執行 | 【官方】Anthropic；本文第 55.3 節 |
| **多 agent（第 8.2 節）** | 腳本派出的 subagent 是多 agent 的一種形式；取捨（協調成本、錯誤傳遞）相同 | 本文第 8.2 節 |
| **Subagent（第 29 到 33 節）** | Workflow 的工作者是 subagent；差別在誰決定派誰：Subagent 是主 agent 逐輪委派，Workflow 是腳本 | 【官方】workflows 頁面的比較表；【本庫】Claude-Agent §1.4 |
| **Hook（第 34 到 38 節）** | 要保證行為仍然靠 hook 與權限設定；hook 是否對 workflow 內的 agent 觸發沒有查到 | 本文第 56.3 節 |
| **Plugin（第 39 到 43 節）** | Workflow 腳本可以放在 plugin 的 `workflows/`，並有命名空間 | 【官方】workflows 頁面；【本庫】Claude-Plugin-Internal |
| **框架（第 8.3 節）** | LangGraph、n8n 是同方向的不同載體 | [AI-Agent-Frameworks](AI-Agent-Frameworks.md) |

### 58.1 RAG、Skill、MCP、Subagent、Hook、Plugin、CLAUDE.md、Memory、Workflow：誰決定、何時進 context

【整理】把前面各組放在同一張表，這次加上 Workflow 與「誰決定下一步」：

| | 誰寫或誰提供 | 誰決定下一步 | 什麼時候進 context | 詳細說明 |
|---|---|---|---|---|
| **CLAUDE.md** | 你 | 模型詮釋 | 啟動就載入，常駐 | 第 44 到 48 節 |
| **Skill** | 人（可能是第三方） | 模型詮釋 | 名稱與描述常駐；本文按需 | 第 18 到 23 節 |
| **Memory** | Claude 或你的應用程式 | 模型詮釋 | 索引常駐；主題檔按需 | 第 49 到 53 節 |
| **MCP** | server 的提供者 | 模型決定是否呼叫；工具行為確定 | 工具名稱常駐，完整 schema 延後 | 第 18 到 23 節 |
| **RAG** | 知識庫與索引的維護者 | 檢索流程（固定或由模型決定） | 查詢時取回的片段進 context | 第 24 到 28 節 |
| **Subagent** | 你或 plugin 定義 | 主 agent 逐輪委派 | 在獨立 context，只有摘要回來 | 第 29 到 33 節 |
| **Hook** | 你 | **事件觸發，不經模型** | 在 context 外執行；輸出才進來 | 第 34 到 38 節 |
| **Plugin** | 作者 | 取決於包了什麼 | 打包層，本身不另佔 context（【推論】） | 第 39 到 43 節 |
| **Workflow** | Claude 寫腳本（可存成指令重用） | **腳本** | 腳本在 context 外；只有最後結果進來 | 第 54 到 58 節 |

常見的組合（【推論】）：**CLAUDE.md 與 Skill 由人寫、可審核；Memory 讓 Claude 累積個人與專案心得；一定要發生的交給 hook；要處理大量單位時，把流程交給 workflow，並以 skill 寫清楚每個單位的做法；多個 repo 共用時打包成 plugin。**

---

## 59. Skill 與 Command：一句話差異

![圖：Skill 與 Command 的對照：兩個檔案建立同一個 /deploy；Skill 是 .claude/skills/deploy/SKILL.md，目錄格式，能帶附帶檔，官方說新做的請用 skill；Command 是 .claude/commands/deploy.md，單檔格式，沒有附帶檔，官方稱為較舊的格式但仍有效，沒有說棄用；兩者運作相同，因為自訂指令已併入 skill](figures/agent-skill-command-compare.svg)

這一組和前面幾組不同：**它們不是兩個不同的機制**。【官方】Claude Code 的 skills 頁面（本次有開啟，經抓取工具回傳，部分是逐字、部分是摘要）說：「Custom commands have been merged into skills. Your existing `.claude/commands/` files keep working. Claude can invoke them without you typing the command.」也就是說，`.claude/commands/deploy.md` 與 `.claude/skills/deploy/SKILL.md` **都會建立 `/deploy`，運作相同**；頁面稱前者是「較舊的格式，仍然有效」（the older format and still works），並建議「新做的請用 skill」（Prefer a skill for new work）。**官方頁面沒有說 `commands/` 被棄用**。

| | **Skill（`skills/<名稱>/SKILL.md`）** | **Command（`commands/<名稱>.md`）** |
|---|---|---|
| 一句話 | 目錄格式的可叫用指示 | 單檔格式的可叫用指示；較舊，仍有效 |
| 檔案 | 一個目錄：`SKILL.md` 加附帶檔（參考檔、腳本） | 單一 markdown 檔，**沒有附帶檔** |
| frontmatter | 全部欄位 | 與 skill 相同，**除了 `name` 與 `paths`** |
| 叫用 | 你用 `/名稱`，或 Claude 依描述自行叫用 | 同左（官方：Claude 也可以自行叫用） |
| 同名時 | **skill 優先** | 被同名 skill 蓋過 |
| 官方建議 | 新做的請用 | 舊的繼續能用；要附帶檔就轉成 skill |

「Command」這個字在 Claude Code 裡**有三種不同的意思**，先分清楚：

| 說法 | 是什麼 | 與 Skill 的關係 |
|---|---|---|
| **自訂指令**（`.claude/commands/*.md`） | 單檔 markdown，檔名就是 `/名稱` | **已併入 skill**；本節以後的主角 |
| **內建指令**（`/clear`、`/compact`、`/context` 等） | 行為寫在 CLI 裡，執行固定邏輯，不是 prompt | 不同的東西，只是都用 `/` 開頭（第 60.3 節） |
| **Codex 的 custom prompts**（`~/.codex/prompts/`） | 以 `/prompts:<名稱>` 執行的 markdown | 另一個產品；官方寫已棄用，改用 skills（第 60.5 節；只讀到搜尋摘要） |

【整理】所以這一組的核心不是「兩個機制誰比較好」，而是：**舊的單檔格式與新的目錄格式，差在能不能帶附帶檔與 `paths`，以及官方的建議**；真正容易搞混的，是 `/` 後面其實有好幾種東西。

---

## 60. 各自怎麼運作與逐項比較

### 60.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 60.2 Command（`commands/*.md`）怎麼運作

以下【官方】內容取自 Claude Code 的 skills 頁面（約 11 萬字元，**只有前約 4 萬字元是逐字**，其餘是抓取工具的摘要，標「摘要」處不是逐字）與 plugins-reference 頁面（完整讀到）。

- **位置**：專案的 `.claude/commands/<名稱>.md`；用 `--add-dir` 加進來的目錄也會載入它的 `.claude/commands/`（摘要）。**個人層級的位置，本次沒有核對。**
- **格式**：單一 markdown 檔，前面可加 YAML frontmatter；官方（逐字）：command 檔「支援與 skill 相同的 frontmatter，除了 `name` 與 `paths`」。常用欄位（摘要）：`description`、`argument-hint`、`arguments`、`disable-model-invocation`、`user-invocable`、`allowed-tools`、`model`、`context`（設 `fork` 在 subagent 執行）、`agent`、`hooks` 等；所有欄位都是選填，**未知欄位會被靜默忽略**。
- **誰能叫用**（摘要）：預設你和 Claude 都可以叫用，描述會在 context；`disable-model-invocation: true` 只有你能叫用，**描述不進 context**；`user-invocable: false` 從 `/` 選單隱藏，只有 Claude 能用，描述仍在 context。
- **參數**（摘要）：`$ARGUMENTS` 是整串參數；`$ARGUMENTS[N]` 或 `$N` 依位置（從 0 開始，支援引號）；`$名稱` 對應 `arguments` 宣告的具名參數；沒有任何佔位符接收參數時，Claude Code 會在最後附上 `ARGUMENTS: <值>`；字面的 `$` 用反斜線跳脫。頁面把這些寫在 skill 的說明裡；**command 檔是否逐項相同，我沒有逐項核對**（【推論】依「frontmatter 相同」類推）。
- **shell 注入**（逐字與摘要）：`` !`git diff HEAD` `` 這種寫法會在 Claude 看到內容**之前**執行，輸出取代原位置；也有以 ` ```! ` 開頭的多行寫法。摘要的規則：逾時 2 分鐘；結束碼非 0 會中止這次叫用（搜尋或比對類指令的結束碼 1 例外）；依權限規則檢查、**不會彈出詢問**；`allowed-tools` 可預先放行；`PreToolUse` hook 不會對它觸發，要用 `PreSkillShellCommand`；`disableSkillShellExecution` 可整個關掉。
- **同名優先序**（官方表，摘要）：同名的 skill 與 `.claude/commands/` 檔案，**skill 執行**；企業層優先於個人層、個人層優先於專案層；你的 skill 會取代同名的 bundled skill（除非名稱被保留）；你的 skill 會取代同名的內建指令（本機終端），但**不含內建指令的別名**；plugin 的 skill 帶命名空間（`/plugin名稱:skill名稱`），所以可並存。
- **串接**（【官方】commands 頁面逐字）：指令只在**訊息開頭**才會被辨識，後面的文字成為參數；`/skill-a /skill-b do XYZ` 會載入兩個 skill，並把後面的文字當參數交給各自，最多串接 6 個。
- **載入與預算**（摘要）：描述共用約 1% 的 context 視窗，用最少的先被截掉；每個項目的 `description` 加 `when_to_use` 截在 1,536 字元；本文只在用到時載入，載入後留在 context；壓縮後保留最近一次叫用，每個 skill 前 5,000 token、合計 25,000 token（與本庫 [Claude-Context](Claude-Context.md) 一致）。
- **附帶檔**：單檔 command **沒有**；官方（摘要）說要加腳本，就把 `.claude/commands/deploy.md` 轉成 `.claude/skills/deploy/SKILL.md`。
- **plugin 裡的 `commands/`**（【官方】plugins-reference 逐字）：「Flat Markdown command files. Prefer `skills/` for new plugins.」`commands` 欄位會**取代**預設的 `commands/` 掃描；頁面沒有寫 `legacy` 或 `deprecated`，**也沒有說明單檔 `commands/*.md` 的命名空間規則**（命名空間的例子只出現在 `commands` 物件對映的寫法）。【本庫】[Claude-Plugin-Internal](Claude-Plugin-Internal.md) 寫「commands 是舊格式，新做的請用 skill」。

### 60.3 `/` 後面的幾種東西

![圖：輸入 / 之後可能是四種東西：內建指令，行為寫在 CLI 裡，執行固定邏輯；Skill，prompt 交給 Claude，包含你的 skill、舊的 commands 檔案與官方內建的 bundled skill；Workflow，內建腳本扇出多個 subagent；其他來源，MCP 提示與帶命名空間的 plugin skill](figures/agent-skill-command-kinds.svg)

【官方】commands 頁面（前約 4 萬字元逐字，其餘為摘要）：

- **內建指令**：「Most are built-in commands whose behavior is coded into the CLI.」；skills 頁面（逐字）說 bundled skill 是 prompt 型，「give Claude detailed instructions and let it orchestrate the work using its tools」，**大多數內建指令則是直接執行固定邏輯**。
- **Skill**：表中以 **[Skill]** 標示的是 bundled skill，「works like skills you write yourself: a prompt handed to Claude」；例如 `/batch`、`/code-review`、`/claude-api`。頁面說「要加自己的指令，請看 skills」。
- **Workflow**：以 **[Workflow]** 標示，是 bundled 的動態 workflow，扇出到許多 subagent（例如 `/deep-research`，見第 54 到 58 節）。
- **其他來源**：MCP server 可以提供「提示」，顯示成指令（摘要）；**命名格式（例如 `mcp__server__prompt`）本頁沒有寫**（【未驗證】）；plugin 的 skill 帶命名空間。
- **怎麼知道是哪一種**：頁面**沒有說** `/` 選單會標示哪些是 skill、哪些是內建；表格裡的粗體 **Skill** 是文件的標記，不是選單的功能。本庫的指令表（【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 三）用「內建、[S]、[W]」標示類型，並說明該版本的比對方式。
- **有些內建指令可以被 Claude 呼叫**（摘要）：例如 `/init`、`/security-review` 可經 Skill 工具叫用，`/compact` 不行。

### 60.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Skill（目錄） | Command（單檔） |
|---|---|---|
| 位置 | `skills/<名稱>/SKILL.md` | `commands/<名稱>.md` |
| 附帶檔 | 可以 | 沒有 |
| frontmatter | 全部 | 同 skill，除了 `name`、`paths` |
| `paths`（限定適用的檔案） | 可以 | 不行 |
| 誰能叫用 | 你與 Claude（可限制） | 同左 |
| 同名時 | 優先 | 被蓋過 |
| 官方的態度 | 新做的請用 | 較舊，仍有效；沒說棄用 |
| plugin 裡 | `skills/`（命名空間） | `commands/`（「新做請用 skills/」）；單檔的命名空間規則頁面沒寫 |
| 載入 | 描述常駐；本文用到才載入 | 同左（官方說已併入）（【推論】細節以頁面為準） |
| 失敗方式 | 沒觸發、誤觸發、沒照做 | 同左；另有名稱被 skill 蓋過、搬家後行為改變 |
| 安全面 | 第三方指示與腳本（第 22.2 節）；shell 注入 | 同左 |
| 能否保證行為 | 不能 | 不能 |

### 60.5 其他產品的對照：OpenAI Codex（簡述）

⚠️ `developers.openai.com` 在這個環境連不上，**我沒有開啟任何 Codex 官方頁面**，以下只來自搜尋摘要與【本庫】。

- 【官方】搜尋摘要：Codex 的 **custom prompts 已棄用**，官方文件建議改用 skills；檔案在 `~/.codex/prompts/`，只掃描該資料夾最上層的 markdown，以 `/prompts:<名稱>` 執行。
- 【第三方】搜尋摘要：skills 在啟動時自動發現，可隱式叫用與在 repo 層級分享（repo 層級的路徑有來源寫 `.agents/skills/`，另一個例子寫 `~/.codex/skills/`，**我沒有確認**）；有部落格說升級到 v0.117.0 後 `/prompts:` 指令消失，另一份說舊的還能用、只是不再有新功能，**我沒有找到官方來源能確認哪個正確**。
- 【本庫】[CodeX-CLI](CodeX-CLI.md)：`CODEX_HOME` 含 skills；有 `/skills` 斜線指令「瀏覽並套用 skills」。本庫沒有整理 custom prompts。

【整理】兩個產品的走向相似（單檔的自訂 prompt 讓位給 skill），但**細節與時間點不同**，不要把 Claude Code 的「已併入、仍有效」搬去 Codex。

---

## 61. 怎麼選與搭配

![圖：Skill 還是 Command：新做用 Skill；現有 commands 不必急著搬；要附帶檔用 Skill；只想自己手動觸發設 disable-model-invocation；只想讓 Claude 用設 user-invocable false；CLI 本身的功能用內建指令；團隊共用用 Skill 或 plugin；Codex 的 custom prompts 已棄用](figures/agent-skill-command-choose.svg)

### 61.1 先問三個問題（【建議】）

| 問題 | 傾向 |
|---|---|
| 這是新做的，還是現有的 `commands/*.md`？ | 新做 → skill；現有的 → 可繼續用，不必急著搬 |
| 要不要附帶檔（參考檔、腳本）或 `paths`？ | 要 → skill（單檔 command 沒有附帶檔，也不支援 `paths`） |
| 誰來觸發？ | 只有你 → `disable-model-invocation: true`；只有 Claude → `user-invocable: false`；都可以 → 預設 |

### 61.2 把 `commands/*.md` 搬成 skill（【建議】，沒有實測）

官方只說「要加腳本就轉成 skill」，沒有寫完整流程；以下是我依上面的規則整理的步驟：

```text
.claude/commands/deploy.md   →   .claude/skills/deploy/SKILL.md
```

1. **建目錄、搬內容**：把原檔內容放進 `.claude/skills/deploy/SKILL.md`；frontmatter 照用（官方：兩者相同，除了 `name` 與 `paths`；skill 的名稱預設取目錄名）。
2. **確認 `/deploy` 仍可叫用**：同名時 skill 優先（官方表），所以新的會取代舊的；搬完**把舊檔刪掉**，避免之後有人看到兩份而混淆。
3. **看一下 `description`**：skill 靠描述被找到；原本就只想手動叫用的，加 `disable-model-invocation: true`（官方說 command 本來就可以被 Claude 自行叫用）。
4. **需要時再加**：附帶檔、`paths`、`context: fork`。
5. **plugin 裡的 `commands/`**：官方說新做請用 `skills/`；搬法相同，搬完驗證 `/plugin名稱:名稱`（單檔 `commands/` 的命名空間規則官方沒寫，要實際確認）。

### 61.3 搭配方式

| 組合 | 做法 | 例子（示意，不是本庫已有的實作） |
|---|---|---|
| **手動觸發的 skill＋shell 注入** | `disable-model-invocation: true`，用 `` !`指令` `` 預先帶入資料 | `/pr-summary` 先執行 `` !`gh pr diff` `` 再交給 Claude 摘要 |
| **串接** | `/skill-a /skill-b 任務`（最多 6 個） | `/review /changelog 這次發版` |
| **Skill＋subagent** | frontmatter 設 `context: fork` 與 `agent` | 見第 29 到 33 節 |
| **Skill＋plugin** | 打包後以 `/plugin名稱:名稱` 分發 | 見第 39 到 43 節 |
| **Skill＋hook** | 使用者輸入的斜線指令展開成 prompt 時有 `UserPromptExpansion` 事件（【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 十七，標為可阻擋）；shell 注入另有 `PreSkillShellCommand`（摘要） | 見第 34 到 38 節；要擋危險輸入，先確認事件在你的版本上的行為 |

### 61.4 選擇時的取捨（【建議】）

- **新做的用 skill**：官方建議，也不會再碰到「要附帶檔才發現要搬」。
- **舊的 commands 不用急著搬**：官方說仍然有效，沒有棄用的說法；有第三方文章說某版本棄用，與官方頁面不符（【未驗證】）。
- **只想手動觸發就明講**：設 `disable-model-invocation: true`，描述也不佔常駐 context。
- **別用內建指令的名稱**：同名時你的 skill 會取代內建指令（官方表，不含別名），行為會讓人意外。
- **別把規則放進指令**：永遠要遵守的放 CLAUDE.md（第 44 到 48 節）；一定要發生的交給 hook。

---

## 62. 常見誤解與風險

### 62.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Command 和 Skill 是兩個不同的機制」 | 官方：自訂指令已併入 skill；兩種放法都建立同名指令，運作相同 |
| 「`commands/` 已經棄用，會失效」 | 官方：較舊的格式，仍有效；**沒有說棄用**。第三方文章說某版本棄用，與官方不符（【未驗證】） |
| 「Command 只有我能叫用，Claude 不會自己用」 | 官方：Claude 也可以自行叫用；要避免就設 `disable-model-invocation: true` |
| 「`/` 後面的都是 prompt」 | 內建指令是 CLI 的固定邏輯；bundled skill 才是交給 Claude 的 prompt；還有 workflow 與其他來源（第 60.3 節） |
| 「單檔 command 可以附帶腳本」 | 不行；要附帶檔就轉成 skill |
| 「同名時誰蓋誰說不準」 | 官方有表：skill 優先於 command；企業層、個人層、專案層依序；你的 skill 會取代 bundled skill 與內建指令（不含別名） |
| 「skill 能取代任何內建指令的功能」 | skill 是交給 Claude 的 prompt；內建指令直接執行固定邏輯；同名只是遮蔽，不是換掉它的實作（【推論】） |
| 「Codex 也有一樣的『已併入』」 | 不同：custom prompts 官方寫已棄用、改用 skills（搜尋摘要）；時間點與細節不同 |
| 「Skill 和 Workflow 一樣」 | 都能存成 `/名稱`，但 workflow 是腳本（第 54 到 58 節） |

### 62.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **shell 注入在 Claude 看到之前就執行** | 官方摘要：依權限規則檢查、**不會彈出詢問**；`allowed-tools` 可預先放行；`PreToolUse` hook 不會觸發 | 預先放行要保守；要攔就用 `PreSkillShellCommand`；不需要就設 `disableSkillShellExecution` |
| **第三方的指令或 skill** | 指示與腳本會以你的權限執行或影響 Claude | 安裝前讀過；見第 22.2 節與第 42 節 |
| **名稱被遮蔽** | 同名 skill 蓋過 command、bundled skill 與內建指令 | 取名避開內建指令；搬家後確認 `/名稱` 跑的是哪一份 |
| **搬家後行為改變** | skill 優先；`paths` 只有 skill 支援；描述要寫清楚才會被找到 | 搬完逐一試過；刪掉舊檔 |
| **描述把 context 擠滿** | 描述共用約 1% 視窗，最少用的被截（摘要） | 少用的設 `disable-model-invocation: true`（描述不進 context） |
| **欄位的可攜性** | 官方摘要：claude.ai 上傳與 Skills API 只接受部分欄位，其他鍵（如 `argument-hint`）會報錯 | 要跨環境時只用通用欄位 |
| **MCP 提示當指令** | 內容由 server 提供，不是你寫的（【推論】） | 與 MCP 工具描述同等看待（第 22.2 節） |
| **把 Codex 的經驗搬過來** | 兩個產品的棄用時間與路徑不同，來源之間還有出入 | 以現行官方文件為準 |

---

## 63. 與前面章節的關係，以及 Command 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **Skill（第 18 到 23 節）** | Command 是 skill 的舊格式；載入方式與風險相同（第 19.1 節、第 22.2 節） | 【官方】skills 頁面 |
| **Plugin（第 39 到 43 節）** | plugin 的 `commands/` 是單檔格式，新做請用 `skills/`；命名空間 `/plugin名稱:名稱` | 【官方】plugins-reference；【本庫】Claude-Plugin-Internal |
| **Workflow（第 54 到 58 節）** | `/` 後面的第三種東西：bundled workflow（如 `/deep-research`）；存成指令的 workflow 長得像 skill，本質是腳本 | 本文第 60.3 節 |
| **Hook（第 34 到 38 節）** | `UserPromptExpansion` 事件；shell 注入的 `PreSkillShellCommand` | 【本庫】Claude-Code-CLI；摘要 |
| **Subagent（第 29 到 33 節）** | `context: fork` 與 `agent` 讓指令在 subagent 執行 | 【官方】skills 頁面摘要 |
| **指令清單** | 內建、skill、workflow 的標示與完整清單 | 【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 三 |

### 63.1 Command 在十者的總表裡放哪

第 58.1 節的總表以「誰決定下一步、何時進 context」排了九個主題。**Command 不另列一列**：它是 Skill 的舊格式，兩者的載入方式、誰決定、能否保證行為都相同（官方：已併入）。【整理】下表只回答「同一個 `/名稱` 背後可能是什麼」：

| 你輸入 `/名稱` | 背後是 | 誰決定下一步 | 詳細說明 |
|---|---|---|---|
| 你自己的 skill 或 command | 交給 Claude 的指示 | Claude（模型詮釋） | 第 18 到 23 節、本章 |
| bundled skill（`/batch`、`/code-review`） | 官方內建的 prompt | Claude | 第 60.3 節 |
| 內建指令（`/clear`、`/compact`） | CLI 的固定邏輯 | **CLI 的程式碼** | 第 60.3 節 |
| bundled workflow（`/deep-research`） | 腳本 | **腳本** | 第 54 到 58 節 |
| MCP 提示 | server 提供的範本 | 取決於內容 | 第 19.2 節（命名未確認） |
| plugin 的 skill | 打包後的 skill | Claude | 第 39 到 43 節 |

---

## 64. Skill 與 Rule：一句話差異

![圖：Rule 與 Skill 的對照：Rule 是放在 .claude/rules 的規定，沒有 paths 的啟動就載入，有 paths 的在碰到相符檔案時才載入，由位置與動作決定載入，不能用斜線名稱叫用，只有 paths 欄位會被讀；Skill 是按需的做法，只有名稱與描述常駐，本文被叫用或描述符合時才進對話，可以帶附帶檔與腳本；兩者都只是放進 context 的文字，不保證遵守](figures/agent-skill-rule-compare.svg)

第 44 到 48 節比了 Skill 與 CLAUDE.md，其中順帶提到 `.claude/rules/`。這一組把 Rule 單獨拿出來：它**和 CLAUDE.md 一樣是被模型讀的指示文字**，但可以**依檔案位置按需載入**，所以最容易和 Skill 混在一起。本章的「Rule」指 Claude Code 的 **`.claude/rules/*.md`**；Cursor 的 rules 與權限規則（allow／deny）見第 65.4 節，只簡述。

| | **Rule（`.claude/rules/`）** | **Skill** |
|---|---|---|
| 一句話 | **規定**：一律要這樣、不要那樣（是什麼） | **做法**：要做某件事時照這個步驟（怎麼做） |
| 什麼時候進 context | 沒有 `paths:` 的啟動就載入；有 `paths:` 的在碰到相符檔案時才載入 | 只有名稱與描述常駐；本文被叫用或描述符合時才進對話 |
| 誰決定載入 | **位置與動作**（啟動，或讀寫相符檔案） | 你用 `/名稱` 叫用，或 Claude 依描述比對 |
| 能不能 `/名稱` 叫用 | 不能 | 能 |
| 能帶附帶檔與腳本 | 不能（單一 markdown 檔） | 能 |
| 性質 | 建議（Claude 盡量遵守，不保證） | 建議（Claude 讀了再詮釋，結果會變） |

【官方】memory 頁面（本次有開啟，前約 72% 逐字，其餘為抓取工具的摘要）對兩者的分工是這樣寫的：

> Rules load into context every session or when matching files are opened. For task-specific instructions that don't need to be in context all the time, use skills instead, which only load when you invoke them or when Claude determines they're relevant to your prompt.

> If an entry is a multi-step procedure or only matters for one part of the codebase, move it to a skill or a path-scoped rule instead.

【整理】三個對照軸：

- **規定與流程**：Rule 放「一律要這樣」的約束與慣例（命名、禁用的函式庫、測試要怎麼寫）；Skill 放「要做這件事時」的多步驟流程。
- **誰決定載入**：Rule 的載入由位置與動作決定，**不靠模型判斷**；Skill 有一半靠模型判斷描述是否符合，所以可能沒觸發或誤觸發。
- **範圍的表達方式**：Rule 用 `paths:` 限定檔案；Skill 也有 `paths`（見第 65.2 節），但用途是「啟動該 skill 的檔案」，載入細節沒有讀到。

---

## 65. 各自怎麼運作與逐項比較

### 65.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被叫用或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 65.2 Rule 怎麼運作

![圖：Rule 與 Skill 什麼時候進 context：啟動就載入的有沒有 paths 的 rules 與 skill 的名稱描述；之後才進來的有 paths 的 rules 在讀寫相符檔案時載入、skill 本文在被叫用或描述符合時載入；執行 compact 之後沒有 paths 的 rules 與根 CLAUDE.md 重新注入，有 paths 的 rules 要等再次碰到相符檔案才載入](figures/agent-skill-rule-flow.svg)

**位置與發現**（【官方】memory 頁面）：

- 把 markdown 檔放在專案的 `.claude/rules/`，**每個檔案管一個主題**，檔名要有意義（如 `testing.md`、`api-design.md`）；**會遞迴找所有 `.md`**，可以用子目錄（如 `frontend/`、`backend/`）整理。
- 個人層級放在 `~/.claude/rules/`，對你機器上的所有專案生效；設了 `CLAUDE_CONFIG_DIR` 就改放在 `$CLAUDE_CONFIG_DIR/rules/`。
- **支援 symlink**，可以維護一份共用規則再連到多個專案。指向工作目錄之外的 symlink 被當作外部匯入：要先核准，之後**只有不含 `paths` 的才會載入**；指到網路路徑（如 UNC `\\server\share`、`/net`、`/Network`）的**不會載入**。

**`paths:` 欄位**（【官方】memory 頁面，逐字部分）：

```yaml
---
paths:
  - "src/api/**/*.ts"
---
```

- 有 `paths:` 的規則「只在 Claude 處理相符檔案時才套用」。**`paths` 是 Claude Code 從規則檔讀的唯一欄位，其他欄位會被忽略，不會報錯。**
- 路徑的基準：專案規則是「該規則所在 `.claude` 資料夾的上一層」；個人規則是 session 的主要工作目錄。
- 寫法：YAML 清單或逗號分隔字串；支援大括號展開（如 `"src/**/*.{ts,tsx}"`），展開後上限是 1,000 個樣式與 4 MiB。**樣式有 `[` 但讀不成合法的括號運算式，就整條無效、什麼都不比對**，其他樣式照常。
- **YAML 解析失敗時**，Claude Code 會忽略整段 frontmatter，**把這條規則當作沒有 `paths` 來載入**（官方原文）。

**什麼時候載入**（【官方】memory 頁面）：

| 類型 | 載入時機 |
|---|---|
| 沒有 `paths:` | **啟動就載入**，與 `.claude/CLAUDE.md` 同樣的優先序 |
| 有 `paths:` | Claude 對相符檔案使用 Read、Write 或 Edit 時載入；用 Bash 的 `cat`、`head` 讀單一檔案這種算讀取的指令也會載入 |

頁面只寫了讀、寫、編輯會觸發，**沒有寫「只是列出檔案」會不會觸發**；【推論】沒有碰過相符檔案，規則就不在 context。

**優先序與衝突**（【官方】memory 頁面）：個人規則先於專案規則載入，所以專案規則在 context 裡排得比較後面；**兩邊都不會覆寫對方，衝突時 Claude 可能照任一邊做**，所以要保持一致。沒有 `paths` 的規則與 CLAUDE.md 之間，頁面只說「同樣的優先序」，沒有給出先後。

**壓縮後**（【官方】摘要＋【本庫】）：頁面摘要說根目錄 CLAUDE.md 會從磁碟重新注入，子目錄 CLAUDE.md 與有 `paths:` 的規則「按需再載入」；本庫 [Claude-Context](Claude-Context.md) 的整理是無條件 rules 重新注入，有 `paths:` 的屬於對話歷史、會被摘要掉。兩者不衝突：**有 `paths:` 的規則在壓縮後不在 context，要等再次碰到相符檔案**。

**其他控制**：

- **`claudeMdExcludes`**（【官方】逐字）：用路徑或 glob 排除特定的 CLAUDE.md 或規則檔（例：`"/home/user/monorepo/other-team/.claude/rules/**"`）；管理員層級的 CLAUDE.md 不能被排除；symlink 的規則要對任一個路徑寫樣式。
- **Skill 也有 `paths`**（【官方】skills 頁面摘要）：欄位說明是「啟動該 skill 的檔案 glob」，寫法與 path-specific rules 相同、相對於主要工作目錄；單檔 `commands/` 不支援，上傳到 claude.ai 或 Skills API 的 skill 不收 `paths`。**載入或顯示的確切時機我沒有讀到**（【未驗證】），所以不能把它當成與 rule 的 `paths:` 同一種行為。
- **`--setting-sources` 排除 `project`** 時，專案規則會被跳過（【官方】）。
- **`InstructionsLoaded` hook**（【官方】摘要）：可以記錄哪些 CLAUDE.md 與規則檔在何時、為何被載入；用來除錯 `paths:` 規則特別有用。
- **大小**（【官方】摘要）：頁面摘要提到有 `paths:` 的規則受單檔大小上限（200K context window 對應 40,000 字元）約束，超過只收到開頭；我沒有核對逐字原文。

### 65.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Rule（`.claude/rules/`） | Skill |
|---|---|---|
| 適合放 | 規定、限制、慣例、對某類檔案的特殊要求 | 有步驟的流程、檢查清單、領域知識 |
| 單位與格式 | 單一 markdown 檔，一個主題；只讀 `paths` 欄位 | 目錄（`SKILL.md` 加附帶檔）；frontmatter 欄位多 |
| 載入 | 啟動，或碰到相符檔案時 | 名稱與描述常駐；本文按需 |
| 誰決定 | 位置與動作 | 你叫用，或模型依描述 |
| 叫用 | 無（不能 `/名稱`） | `/名稱` 或模型自動 |
| 確定性 | 載入是確定的（位置對、檔案碰到就載入）；是否照做不確定 | 載入本身不確定；照做也不確定 |
| 路徑條件 | `paths:`：碰到相符檔案時載入 | `paths` 也存在，但載入細節沒有讀到（【未驗證】） |
| 成本 | 沒有 `paths:` 的每次請求都付費；有 `paths:` 的碰到才付費 | 描述累加；本文用到才付費 |
| 壓縮後 | 沒有 `paths:` 的重新注入；有 `paths:` 的要重新觸發 | 本文重新注入，有大小上限 |
| 範圍與階層 | 個人（`~/.claude/rules/`）、專案（`.claude/rules/`） | 個人、專案、plugin、組織 |
| 附帶檔與腳本 | 沒有 | 有 |
| 分發 | 複製、進 git 或 symlink | 可打包成 plugin（第 39 到 43 節）；rules 能否放進 plugin，我沒有查到（【未驗證】） |
| 失敗方式 | 衝突、`paths` 寫錯而沒載入、YAML 壞掉變成常駐、過長被截斷 | 沒觸發、誤觸發、描述重疊、沒照做 |
| 能否保證行為 | 不能 | 不能 |

### 65.4 其他產品與「rule」這個詞的其他意思

**同一個詞，不同東西**（【整理】）：

| 說法 | 指什麼 | 與本章的關係 |
|---|---|---|
| `.claude/rules/*.md` | Claude Code 的指示檔，進 context | **本章主題** |
| 權限規則（allow／deny） | 設定檔裡的規則，由 CLI 的程式碼執行 | **會強制**，與 rule 檔不同層；見第 34 到 38 節 |
| Cursor 的 rules | Cursor 編輯器的專案規則 | **我沒有查證**（【未驗證】）；本庫沒有整理，不能把本章的細節套過去 |
| OpenAI Codex 的 `AGENTS.md` | 常駐的指示檔 | 本庫的對照見第 45.4 節（【本庫】）；Codex 是否有類似 `paths:` 的條件載入，我沒有查 |

---

## 66. 怎麼選與搭配

![圖：Rule 還是 Skill：依需求選擇：一律要遵守的規定寫成沒有 paths 的 rule；只對某目錄或某類檔案適用的慣例寫成有 paths 的 rule；有步驟的流程與附範例或腳本的規定寫成 Skill；第三次貼同一份流程存成 Skill；CLAUDE.md 太長依主題拆成 rules 並把流程搬到 Skill；多人各自負責一塊各自維護 rule 檔；一定要發生的用 hook 或權限設定](figures/agent-skill-rule-choose.svg)

### 66.1 官方的經驗法則

【官方】memory 頁面（見第 64 節的引文）與【本庫】[Claude-Context](Claude-Context.md) §6.4：

| 觸發情況 | 該加什麼 |
|---|---|
| 一律要遵守的規定 | 寫進 CLAUDE.md 或沒有 `paths:` 的 rule |
| 只對某部分程式碼有意義 | 有 `paths:` 的 rule（或子目錄的 CLAUDE.md） |
| 多步驟流程，不需要一直在 context | Skill |
| 你第三次把同一份流程貼進對話 | 存成 skill |
| 想讓某件事每次都發生，不必開口要求 | hook |

### 66.2 規定和流程混在一起時，怎麼拆（【建議】）

1. **一條規定一句話**：「不要用 X，改用 Y」「測試放在 `tests/`」這種放 rule。
2. **有步驟的搬到 Skill**：只要一條規定長成「先做 A，再做 B，最後檢查 C」，它就是流程，不是規定。
3. **有範例或腳本的搬到 Skill**：rule 只有單一 markdown 檔，附不了檔案。
4. **一個檔案一個主題**：官方也這樣建議；好處是衝突時容易找到來源，也方便分給不同的人維護。
5. **要在壓縮後仍在的規定，就別加 `paths:`**，或搬進根目錄的 CLAUDE.md。
6. **一定要發生的搬到 hook 或權限設定**：rule 與 Skill 都只是請求（第 34 到 38 節）。

### 66.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Rule 寫規定，Skill 寫流程** | 規定放 `.claude/rules/`；做法放 skill，必要時 rule 裡用一句話指到 skill | 「發版流程見 `/release`」寫在 rule，步驟在 skill |
| **Rule＋Hook** | rule 說明規定，hook 或 `permissions.deny` 擋下違規 | 「不要改 `.env`」寫成 rule，再用 `PreToolUse` hook 強制（第 34 節） |
| **有 `paths:` 的 rule＋同範圍的 Skill** | rule 放該目錄的慣例，skill 放該目錄的工作流程 | 前端目錄的元件慣例用 rule，「新增頁面」的步驟用 skill |
| **多人分工（你們的情境）** | 每個負責人維護自己的 rule 檔；共用的流程做成 skill；用 `/context all` 與 `InstructionsLoaded` hook 確認實際載入了誰的 | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 66.4 選擇時的取捨（【建議】）

- **常駐的東西越少越好**：沒有 `paths:` 的 rule 與 CLAUDE.md 一樣每次請求都付費，Skill 的描述也是常駐成本。
- **`paths:` 不是萬靈丹**：它讓規則只在碰到相符檔案時才佔空間，但代價是**碰到之前規則不在**，壓縮後也要重新觸發。
- **規定要寫得讓人能驗證**：能用 hook 或測試檢查的，就別只靠 rule。
- **別讓 Rule 與 Skill 互相矛盾**：兩邊都是 context 裡的指示，沒有仲裁。

---

## 67. 常見誤解與風險

### 67.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「寫在 rule 裡就一定會照做」 | 它是 context，不是強制設定；要強制用 hook 或權限設定 |
| 「Rule 檔可以像 skill 一樣寫 `description` 讓模型挑」 | 官方說 `paths` 是唯一被讀的欄位，**其他欄位會被忽略且不報錯**；rule 的載入不靠描述 |
| 「有 `paths:` 的 rule 一直都在」 | 只在碰到相符檔案時載入；壓縮後不在，要重新觸發 |
| 「`paths:` 寫壞了，規則就不會載入」 | **YAML 壞掉會忽略 frontmatter，規則變成沒有 `paths` 的常駐規則**（官方原文） |
| 「`[` 寫錯只會有警告」 | 該樣式無效、什麼都不比對，其他樣式照常（官方） |
| 「個人規則覆寫專案規則」 | 兩邊都不覆寫，衝突時可能照任一邊做（官方） |
| 「Rule 能用 `/名稱` 叫用」 | 不能；要能叫用，做成 skill |
| 「Rule 和 Skill 擇一」 | 解決不同問題，常搭配（第 66.3 節） |
| 「permission rule 與 rule 檔是同一種」 | 前者由 CLI 執行、會強制；後者只是 context |

### 67.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **每次都付費** | 沒有 `paths:` 的 rule 每次請求都在 | 精簡；只對部分檔案的加 `paths:`；流程搬到 skill |
| **衝突沒有仲裁** | 個人與專案規則互不覆寫；Rule 與 Skill、CLAUDE.md 之間也沒有仲裁 | 定期整理；分工寫清楚；重要的規定只放一處 |
| **`paths:` 沒觸發** | 還沒碰到相符檔案，規則就不在；【推論】只列出檔案、用搜尋看到內容，是否算碰到，頁面沒寫 | 關鍵規定不要只靠 `paths:`；用 `InstructionsLoaded` hook 驗證 |
| **`paths:` 寫錯** | 樣式無效就整條不比對；YAML 壞掉就變成常駐 | 用 `/context all` 確認；改完實際跑一次 |
| **壓縮後消失** | 有 `paths:` 的規則被摘要掉 | 長駐的規定放根 CLAUDE.md 或無條件 rule |
| **過長被截斷** | 【官方】摘要提到單檔大小上限，超過只收到開頭（未核對原文） | 一個檔案一個主題；每檔保持短 |
| **Symlink 沒載入** | 指向工作目錄外的要先核准，之後只有沒有 `paths` 的會載入；網路路徑不會載入 | 共用規則放在可達的位置，改完確認有載入 |
| **外來 repo 的 rules** | 【推論】repo 內的 `.claude/rules/` 會被載入 context，是注入面 | 打開不熟的 repo 前先看它的 `.claude/` |
| **機密與個人資料** | 【推論】rule 每次請求都送出，也常進 git | 不放金鑰、token；個人偏好放 `~/.claude/rules/` 或 `CLAUDE.local.md` |
| **把流程寫成 rule** | 步驟長、每次都付費、還不能叫用 | 搬到 skill |

---

## 68. 與前面章節的關係，以及 Rule 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **CLAUDE.md（第 44 到 48 節）** | 沒有 `paths:` 的 rule 與 `.claude/CLAUDE.md` 同樣的優先序；rules 是把 CLAUDE.md 依主題拆檔的方式 | 本文第 45.2 節、【官方】memory 頁面 |
| **Skill（第 18 到 23 節）** | Skill 的載入與風險相同；兩者的 `paths` 都是 glob，寫法同「path-specific rules」 | 【官方】skills 頁面摘要 |
| **Hook（第 34 到 38 節）** | rule 與 skill 都只是請求；強制要靠 hook 或權限設定；`InstructionsLoaded` 可記錄載入了什麼 | 【官方】memory 頁面摘要 |
| **Plugin（第 39 到 43 節）** | plugin 根目錄的 `CLAUDE.md` 不會載入；plugin 能否帶 rules，我沒有查到 | 【本庫】Claude-Plugin-Internal；【未驗證】 |
| **Command（第 59 到 63 節）** | Command 是 Skill 的舊格式；Rule 不是 command，不能 `/名稱` | 本文第 63 節 |
| **偵錯 Context** | 要看實際載入了哪些規則：`/context all`、`InstructionsLoaded` hook | [Context-Debugging](Context-Debugging.md) |

### 68.1 Rule 放在哪一類

第 58.1 節與 63.1 節的總表以「誰決定下一步、何時進 context」排。**Rule 不另列在 Skill 旁邊**：它與 CLAUDE.md 屬於同一類（常駐或依檔案按需的指示文字）。【整理】下表只回答「同樣是『放進 context 的文字』，各自什麼時候進來」：

| | 什麼時候進 context | 誰決定 | 能否保證行為 | 詳細說明 |
|---|---|---|---|---|
| **CLAUDE.md** | 啟動；子目錄的在讀寫該目錄檔案時 | 位置 | 不能 | 第 44 到 48 節 |
| **Rule（沒有 `paths:`）** | 啟動 | 位置 | 不能 | 本章 |
| **Rule（有 `paths:`）** | 讀寫相符檔案時 | 位置與動作 | 不能 | 本章 |
| **Skill** | 名稱與描述常駐；本文按需 | 你，或模型依描述 | 不能 | 第 18 到 23 節 |
| **Hook** | 在 context 外執行；輸出才進來 | 事件 | 在可阻擋的事件上可以 | 第 34 到 38 節 |

常見的組合（【推論】）：**規定放 CLAUDE.md 與 rules，做法放 Skill，一定要發生的交給 hook 與權限設定；多人分工時，每個人維護自己的 rule 檔，再用 `/context all` 與 `InstructionsLoaded` hook 驗證實際載入了什麼。**

---

## 69. Skill 與 Settings：一句話差異

![圖：Settings 與 Skill 的對照：Settings 是給 Claude Code 這個程式讀的設定，由 CLI 的程式碼讀取並執行，有管理員、命令列、專案 local、專案共享、使用者等層級，permissions、sandbox 與 hooks 可以強制；Skill 是給模型讀的做法，只有名稱與描述常駐，本文被叫用或描述符合時才進對話，是建議不是強制；分工是 Settings 劃界線、Skill 教做法](figures/agent-skill-settings-compare.svg)

前面幾組比較（如 CLAUDE.md、Rule）多半在談「給模型讀的指示」。Settings 不一樣：**它主要不是寫給模型看的文字，而是給 Claude Code 這個程式讀的設定**。所以這一組的核心差別是：**誰讀它、能不能強制**。

| | **Settings（`settings.json` 等）** | **Skill** |
|---|---|---|
| 一句話 | **設定與界線**：能不能做、用什麼模型、哪些功能開著（能不能） | **做法**：要做某件事時照這個步驟（怎麼做） |
| 誰讀它 | **Claude Code 的程式碼** | 模型（Claude） |
| 能不能強制 | 權限與 sandbox 這類鍵**由程式強制** | 不能：模型讀了再詮釋，結果會變 |
| 格式 | 嚴格 JSON | markdown 加 YAML frontmatter |
| 有沒有層級 | 有：managed、命令列、專案 local、專案共享、使用者；較高層覆寫較低層 | 有：個人、專案、plugin、組織，同名依優先序 |
| 能不能 `/名稱` 叫用 | 不能（用 `/config`、`/permissions`、`/status` 檢視與修改） | 能 |

【官方】permissions 頁面（本次有開啟，大部分逐字）寫得很直接：

> Permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or `CLAUDE.md` shape what Claude tries to do, but they don't change these rules.

【整理】三個對照軸：

- **誰讀**：Settings 是程式讀的，所以可以「擋住」模型想做的事；Skill 是模型讀的，只能「請」它照做。
- **界線與做法**：Settings 管「能不能」（權限、sandbox、hooks、模型、環境變數）；Skill 管「怎麼做」。
- **兩者會相交**：Settings 也有管 skill 本身的鍵（開關、來源、shell 注入），見第 70.2 節。

**這一組不是 context 比較**：官方頁面沒有寫 settings 檔的內容是否送給模型；它們的角色是設定，不是指示。要看實際送了什麼，見 [Context-Debugging](Context-Debugging.md)。

---

## 70. 各自怎麼運作與逐項比較

### 70.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 70.2 Settings 怎麼運作

![圖：Settings 的層級與合併：由高到低是管理員 managed、命令列 settings 旗標、專案 local、專案共享、使用者；單一值用最高層的，清單型設定合併，permissions 依 deny、ask、allow 評估，任何一層的 deny 不能被推翻；環境變數高於所有檔案的 model；Skill、rule 與 CLAUDE.md 不在這個堆疊裡](figures/agent-skill-settings-layers.svg)

**檔案與層級**（【官方】settings 頁面，本次完整開啟，逐字）：

| 層級 | 檔案 | 進 git？ |
|---|---|---|
| 使用者 | `~/.claude/settings.json` | 不進；你在這台機器上的所有專案 |
| 專案共享 | `.claude/settings.json` | 進；「in a git repository, commit it so teammates get it」 |
| 專案 local | `.claude/settings.local.json` | 不進；Claude Code 建立時會排除，**手動建立要自己加進 `.gitignore`** |
| 管理員 managed | `managed-settings.json` 與其他受管來源 | 由組織發佈；頁面沒有給各作業系統的路徑 |

另外還有第五個檔案 `~/.claude.json`，存狀態與 `/config` 寫入的全域設定。

**優先序與合併**（【官方】settings 頁面逐字）：

- 優先序，由高到低：**managed、命令列、專案 local、專案共享、使用者**。managed 的鍵不能被你自己的設定檔或 `--settings` 覆寫。
- **單一值**：用設定它的最高層的值。
- **清單**：「Claude Code combines the lists instead of picking one」，也就是各檔案可以加項目，但不會移除別人的。少數鍵例外（如 `fallbackModel`、`availableModels` 不合併）。
- **環境變數不是一層**：在 shell 匯出的 `ANTHROPIC_MODEL` 高於任何檔案的 `model`。
- 有些安全鍵有例外，例如 `disableClaudeAiConnectors` 在任何一層設成 `true` 就生效。
- **格式**：嚴格 JSON，`//` 註解或結尾逗號都是語法錯誤；可加 `"$schema"` 取得自動完成，但 schema 可能落後於最新版本。
- **有些鍵只在 session 啟動時讀一次**，編輯後不影響執行中的 session。

**permissions**（【官方】permissions 頁面，約 82% 逐字，其餘為摘要）：

| 鍵 | 作用（索引表逐字） |
|---|---|
| `permissions.allow` | 不詢問就放行列出的工具使用 |
| `permissions.ask` | 使用前詢問 |
| `permissions.deny` | 擋下列出的工具使用，**包含讀取放機密的檔案** |
| `permissions.defaultMode` | 新 session 的預設權限模式 |
| `permissions.additionalDirectories` | 給 Claude 工作目錄以外的檔案存取 |

- 規則寫法例：`Bash(npm run build)`（完全相符）、`Read(./.env)`、`WebFetch(domain:example.com)`、`Agent(Explore)`。
- **評估順序**（逐字）：「Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome, and rule specificity doesn't change the order.」**allow 不能替 deny 開例外。**「任何一層的 deny，其他層都不能推翻」這句來自頁面摘要，不是逐字。
- **阻擋型 hook 也高於 allow**；PreToolUse hook 回傳 allow 也不能推翻符合的 deny。
- **信任與限制**：`permissions.defaultMode` 的 `auto` 與 `bypassPermissions` 在專案與 local 設定裡不生效（逐字）；共享檔裡的 `permissions.allow` 與 `additionalDirectories` 要等每位隊友信任該資料夾後才生效。

**與 Skill、記憶、hook 有關的鍵**（【官方】settings-reference 頁面的索引列；**該頁約 49 萬字元，只讀到前約 4 萬字元的索引，各鍵的細節沒有讀到**）：

| 鍵 | 索引列的說明 | 與本文的關係 |
|---|---|---|
| `skillOverrides` | 不改 `SKILL.md` 就隱藏或收合某個 skill（摘要） | 以單一 skill 為單位管理 |
| `enabledPlugins` | 依層級開關個別 plugin | 見第 39 到 43 節 |
| `strictKnownMarketplaces` | 限定使用者能加入與安裝的 marketplace 來源（摘要） | 治理第三方 skill 的來源 |
| `disableSkillShellExecution` | 不讓 skill 與自訂指令執行內嵌 shell | 見第 60 節的 shell 注入 |
| `claudeMdExcludes` | 載入記憶時略過指定的 CLAUDE.md | 見第 65.2 節 |
| `autoMemoryEnabled` | 開關 auto memory | 見第 49 到 53 節 |
| `hooks`、`disableAllHooks`、`allowManagedHooksOnly` | 設定 hook；一次關閉；只跑組織發佈的 hook（managed） | 見第 34 到 38 節 |
| `env`、`model`、`sandbox` | 環境變數、啟動時的模型、隔離 Bash 的檔案系統與網路 | 與 skill 無直接關係 |

`Skill(...)` 這種針對 skill 的權限規則：permissions 頁面只在「依輸入參數比對」一節逐字寫到 `Skill(skill:<name>)` 的 deny 規則會比對該 skill 的任一名稱；**`Skill(name)`、`Skill(name *)` 等寫法我沒有在頁面上看到，沒有驗證**。skill frontmatter 的 `allowed-tools`（免詢問放行、不限制可用工具）見第 30 節的整理，是【本庫】內容。

**檢視與修改**（【官方】settings 頁面逐字）：

- `/config`：開啟 Config 分頁，只列一組個人選項，不是所有鍵；可 `/config key=value`。
- `/status`：看有哪些設定來源在作用（`Setting sources`）。
- `/permissions`：檢視與管理工具權限。
- `--settings`：以 JSON 或檔案路徑傳入，效力高於使用者、專案與 local，低於 managed。
- `--setting-sources`：選擇載入哪些來源；可接受的值在已讀的頁面沒有出現。

### 70.3 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Settings | Skill |
|---|---|---|
| 適合放 | 權限、sandbox、hook、模型、環境變數、功能開關 | 有步驟的流程、檢查清單、領域知識 |
| 誰讀 | Claude Code 的程式碼 | 模型 |
| 能否保證行為 | 權限與 sandbox 這類鍵由程式強制 | 不能 |
| 層級 | managed、命令列、專案 local、專案共享、使用者 | 組織、個人、專案、plugin |
| 同鍵或同名怎麼辦 | 單一值最高層勝出；清單合併；deny 任一層都有效 | 同名依優先序，高者勝 |
| 進 context 嗎 | 官方沒有寫檔案內容是否送給模型；它的作用是被程式執行 | 描述常駐，本文按需 |
| 載入或生效時機 | 每次啟動重讀；有些鍵只在啟動時讀一次 | 描述常駐；本文按需；壓縮後重新注入 |
| 附帶檔與腳本 | 沒有（hook 的指令是外部程式） | 有 |
| 分發 | 專案共享檔進 git；managed 由組織發佈 | 可打包成 plugin；組織可強制啟用 |
| 失敗方式 | JSON 語法錯誤、層級被高層蓋掉、清單合併後比預期寬、鍵只在啟動讀 | 沒觸發、誤觸發、描述重疊、沒照做 |
| 寫法與除錯 | `/status` 看來源、`/permissions` 看權限、`$schema` 驗證 | 調整描述；腳本可單獨測試 |

### 70.4 Codex 的對照（【本庫】，官方頁面沒有開啟）

Codex 的設定核心是 `config.toml`；【本庫】[CodeX-CLI](CodeX-CLI.md) 第十七節整理的來源包括使用者層 `config.toml`、profile 檔案（`$CODEX_HOME/<name>.config.toml`，用 `--profile` 疊加）、CLI 的 `-c key=value` 動態覆寫、專案規則與 `AGENTS.md`、環境變數；常見鍵有 `model`、`sandbox_mode`、`approval_policy`，且該文件註明欄位名稱請以你版本的官方參考為準。

**本次查到的官方資料很少**：`developers.openai.com` 在這個環境連不上，GitHub 上的 `docs/config.md` 只有指向官方頁面的連結；唯一取得的原文是「管理員可在 `requirements.toml` 設最上層的 `allow_managed_hooks_only = true`，忽略使用者、專案與 session 的 hook 設定，且這個設定只支援在 `requirements.toml`」。所以 Codex 的**優先序、專案層級的設定檔位置、skill 的啟用與停用鍵、受管設定的完整格式我都沒有查證**（【未驗證】）；本庫也沒有整理。

---

## 71. 怎麼選與搭配

![圖：Settings 還是 Skill：依需求選擇：一定不能發生的用 settings 的 permissions deny 與 sandbox；一定要發生的用 hook；教 Claude 怎麼做用 Skill；一律要遵守的規定用 CLAUDE.md 或 rule；控管團隊用哪些 skill 與 plugin 用 settings 的 enabledPlugins 與 skillOverrides；擋 shell 注入用 disableSkillShellExecution；團隊共用放 .claude/settings.json，個人放 settings.local.json](figures/agent-skill-settings-choose.svg)

### 71.1 一條簡單的分界

【整理】問兩個問題：

1. **這件事一定要發生，或一定不能發生嗎？** 是：用 settings（permissions、sandbox）或 hook。Skill 與 CLAUDE.md 都只是請求。
2. **還是只是在教 Claude 怎麼把事情做好？** 是：用 Skill。

官方的經驗法則與【本庫】[Claude-Context](Claude-Context.md) §6.4 一致：想讓某件事每次都發生，不必開口要求，寫成 hook；Claude 同一個慣例錯了兩次，寫進 CLAUDE.md；第三次貼同一份流程，存成 skill。

### 71.2 用 Settings 管 Skill（【建議】）

| 想做的事 | 用什麼 | 備註 |
|---|---|---|
| 擋掉某些工具或路徑 | `permissions.deny` | 包含讀取放機密的檔案；任何一層的 deny 都有效 |
| 控管團隊裝了哪些 plugin | `enabledPlugins`；組織用 managed 設定 | 見第 39 到 43 節 |
| 限制第三方 skill 的來源 | `strictKnownMarketplaces`（managed） | 索引列為摘要，細節沒有讀到 |
| 隱藏或收合某個 skill | `skillOverrides` | 索引列為摘要；不用改 `SKILL.md` |
| 不讓 skill 與指令跑內嵌 shell | `disableSkillShellExecution` | 在 Claude 看到之前就不會執行（第 60 節） |
| 只允許組織發佈的 hook | `allowManagedHooksOnly`（managed） | 見第 34 到 38 節 |

### 71.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Skill 教做法，Settings 劃界線** | skill 描述流程，settings 限制它能碰什麼 | 發版 skill 可以跑測試與打 tag，但 `git push --force` 在 deny |
| **Skill＋Hook（設在 settings）** | skill 說明規定，hook 在事件上阻擋或補做 | 第 34 到 38 節 |
| **共享檔＋local 檔** | 團隊的權限與 hook 放 `.claude/settings.json`；個人偏好放 `settings.local.json` | 注意共享檔的 allow 規則要等隊友信任資料夾才生效 |
| **managed 設定放底線** | 不能被覆寫的規定交給 managed；其餘讓使用者與專案調整 | 官方：managed 的鍵不能被其他層覆寫 |
| **多人分工（你們的情境）** | 各專案負責人維護自己的 `.claude/settings.json` 與 skill；公司層級的底線放 managed；用 `/status` 看來源 | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 71.4 選擇時的取捨（【建議】）

- **能強制的就不要只靠說明**：可以用 deny 擋住的，不要只寫在 skill 或 CLAUDE.md 裡。
- **共享檔要小心寬鬆**：清單會合併，**共享檔多加一條 allow，就會讓整個團隊的邊界變寬**；改共享檔要像改程式碼一樣審查。
- **底線放最高層**：只有 managed 能保證不被專案覆寫。
- **別把流程塞進 settings**：settings 沒有地方放步驟與範例，那是 skill 的工作。

---

## 72. 常見誤解與風險

### 72.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「在 skill 或 CLAUDE.md 寫『不要讀 .env』就安全了」 | 那只是請求；要擋用 `permissions.deny`（官方：權限規則由 Claude Code 執行，不是模型） |
| 「settings 也是 context 的一部分，Claude 都看得到」 | 官方沒有寫檔案內容是否送給模型；它的作用是被程式執行。不要把需要模型知道的規定只放在 settings |
| 「個人設定可以覆寫專案設定」 | 優先序是 managed、命令列、專案 local、專案共享、使用者；專案蓋過使用者 |
| 「高層的清單會蓋掉低層的」 | 清單是合併；高層不能移除低層的項目 |
| 「allow 可以替某條 deny 開例外」 | 不行；deny 優先，任何一層的 deny 都有效 |
| 「專案設定能把預設模式改成 bypassPermissions」 | 官方：`auto` 與 `bypassPermissions` 在專案與 local 設定裡不生效 |
| 「`settings.local.json` 一定不在 git 裡」 | Claude Code 建立時會排除；手動建立要自己加 `.gitignore` |
| 「`settings.json` 可以寫註解」 | 不行；嚴格 JSON，註解與結尾逗號都是語法錯誤 |
| 「改了馬上生效」 | 有些鍵只在啟動時讀一次 |
| 「Skill 與 Settings 擇一」 | 解決不同問題，常搭配（第 71.3 節） |

### 72.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **只靠說明、沒有強制** | 規定只寫在 skill 或 CLAUDE.md，模型可能不照做 | 關鍵邊界放 deny、sandbox 或 hook |
| **共享檔變寬** | 清單合併，共享檔加一條寬鬆的 allow 會影響全隊 | 審查共享檔；底線放 managed |
| **外來 repo 的設定** | 【推論】repo 內的 `.claude/settings.json` 會被載入，可以含 hooks 與權限規則；官方有信任提示，不代表內容安全 | 打開不熟的 repo 前先看它的 `.claude/`；信任提示不要隨手點同意 |
| **JSON 寫錯** | 語法錯誤、鍵名拼錯 | 用 `$schema` 驗證；改完用 `/status` 與 `/permissions` 看實際生效的 |
| **層級搞混** | 以為改了使用者層就生效，實際被專案或 managed 蓋掉 | `/status` 看來源；記住優先序 |
| **只在啟動時讀** | 改完沒重啟，以為設定沒用 | 重新啟動 session |
| **機密放進 settings** | 【推論】`env` 的值寫在檔案裡，共享檔還會進 git | 機密不放共享檔；用環境變數或 local 檔，並加 `.gitignore` |
| **Skill 的風險** | 第三方 skill 的指示與腳本 | 見第 22.2 節 |

---

## 73. 與前面章節的關係，以及 Settings 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **Hook（第 34 到 38 節）** | hook 的設定寫在 settings 的 `hooks`；`allowManagedHooksOnly` 與 `disableAllHooks` 也在 settings | 【官方】settings-reference 索引列 |
| **Plugin（第 39 到 43 節）** | `enabledPlugins` 依層級開關個別 plugin；`strictKnownMarketplaces` 限定來源 | 【官方】索引列 |
| **CLAUDE.md（第 44 到 48 節）** | `claudeMdExcludes` 略過指定檔；settings 是覆寫語意，CLAUDE.md 是疊加語意 | 【官方】索引列；【本庫】Claude-Context §5.5 |
| **Memory（第 49 到 53 節）** | `autoMemoryEnabled` 開關 auto memory | 【官方】索引列 |
| **Command（第 59 到 63 節）** | `disableSkillShellExecution` 管 skill 與自訂指令的 shell 注入 | 【官方】索引列 |
| **Rule（第 64 到 68 節）** | `--setting-sources` 排除 `project` 會跳過專案規則；權限規則與 rule 檔是不同層 | 本文第 65.2、65.4 節 |
| **Harness 層** | 權限、hook、`allowed-tools` 是 harness 的規則，決定 Skill 與 MCP 能做什麼 | 【本庫】Agentic-Engineering |
| **偵錯 Context** | 看實際載入了什麼：`/context all`、`/status` | [Context-Debugging](Context-Debugging.md) |

### 73.1 Settings 放在哪一類

前面的總表依「何時進 context」排。**Settings 不在這張表裡**：它不是指示文字，是程式讀的設定。【整理】下表把它和會「管到模型能做什麼」的東西放在一起，回答「這件事由誰保證」：

| | 由誰讀或執行 | 能否保證行為 | 詳細說明 |
|---|---|---|---|
| **Settings：permissions、sandbox** | Claude Code 的程式碼 | **能**（官方：由 Claude Code 執行） | 本章 |
| **Hook** | 事件觸發的外部指令 | 在可阻擋的事件上能 | 第 34 到 38 節 |
| **CLAUDE.md、Rule** | 模型 | 不能 | 第 44 到 48 節、第 64 到 68 節 |
| **Skill** | 模型 | 不能 | 第 18 到 23 節 |
| **MCP** | 工具行為由 server 決定 | 工具行為確定，是否呼叫不確定 | 第 18 到 23 節 |

常見的組合（【推論】）：**界線交給 settings 與 hook，規定放 CLAUDE.md 與 rules，做法放 Skill；公司層級的底線放 managed 設定。**

---

## 74. Skill 與 Tool：一句話差異

![圖：Tool 與 Skill 的對照：Tool 是模型能呼叫的動作，定義包含名稱、說明與輸入格式，模型回傳 tool_use，由程式執行，結果以 tool_result 回來，行為由程式碼決定，定義每次請求都計入 input tokens；Skill 是做法，名稱與描述常駐，本文經既有的 Skill 工具載入，模型讀了再詮釋，不新增工具；分工是 Tool 提供能力、Skill 教怎麼用](figures/agent-skill-tool-compare.svg)

這一組的詞最容易混：在 Claude Code 裡，**載入 skill 本身就是一次工具呼叫**（Skill 工具），但 skill 的內容不是工具。兩者的差別是：**Tool 是模型能「做」的事，Skill 是模型「讀」的做法**。

| | **Tool（工具）** | **Skill** |
|---|---|---|
| 一句話 | **能力**：模型能呼叫的動作（做什麼） | **做法**：要做某件事時照這個步驟（怎麼做） |
| 是什麼 | 一個有名稱、說明與輸入格式的定義，加上執行它的程式 | 一份指示（markdown 加 frontmatter），可帶附帶檔與腳本 |
| 行為由誰決定 | **程式碼**（同樣的輸入，行為是確定的） | 模型（讀了再詮釋，結果會變） |
| 誰決定要不要用 | 模型決定是否呼叫 | 你 `/名稱` 叫用，或模型依描述決定 |
| 進 context 的方式 | 工具**定義**每次請求都計入 input tokens；呼叫結果進對話 | 名稱與描述常駐；本文按需載入 |
| 權限怎麼管 | 用工具名稱寫規則，如 `Bash(npm run *)` | 也能用規則管 skill 本身，如 `Skill(deploy *)` |

【官方】tools-reference 頁面（本次有開啟，前約 4 萬字元逐字）對兩者關係的說法：

> To extend Claude with reusable prompt-based workflows, write a skill, which runs through the existing `Skill` tool rather than adding a new tool entry.

【整理】三個對照軸：

- **能做與怎麼做**：Tool 決定「模型有哪些動作可用」；Skill 決定「模型在這些動作上怎麼安排」。
- **確定性**：工具被呼叫後的行為由程式碼決定；但**要不要呼叫、傳什麼參數仍由模型決定**，所以整體行為不確定。
- **Skill 不新增工具**：它的每一步動作，最後都是對既有工具的呼叫，要過同一套權限檢查（第 75.3 節）。

---

## 75. 各自怎麼運作與逐項比較

### 75.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 75.2 Tool 怎麼運作

**API 層的工具呼叫**（【官方】tool use 概覽頁面，本次完整讀到）：

- **定義**：放在請求的 `tools` 參數，每個工具有 `name`、`description` 與 `input_schema`（JSON Schema）。
- **呼叫**：模型回應 `stop_reason: "tool_use"`，內含一個或多個 `tool_use` 區塊（`name`、`id`、`input`）；你的程式執行後，用 `tool_result` 區塊（帶 `tool_use_id`）在下一則使用者訊息送回。這就是第 2.3 節對應的 Action 與 Observation。
- **誰執行**（逐字）：**Client tools**（含你自己定義的，以及 Anthropic 定義 schema 的如 `bash`、`text_editor`）「run in your application」；**Server tools**（如 `web_search`、`web_fetch`、`code_execution`、`tool_search`）「run on Anthropic's infrastructure」。
- **成本**：頁面把 `tools` 參數（工具名稱、說明與 schema）列為計入 input tokens 的項目，另外還有依模型而異的工具使用系統提示。

**Claude Code 的內建工具**（【官方】tools-reference 頁面；約 9.8 萬字元，**前約 4 萬字元逐字**，其餘為摘要）：頁面說工具名稱就是你在權限規則、subagent 工具清單與 hook matcher 裡要用的「exact strings」。常見的：

| 工具 | 作用（頁面逐字或其摘要） |
|---|---|
| `Read` | 讀檔（也能讀圖片、PDF、notebook，摘要） |
| `Edit` | 對檔案做精確的字串取代；需要先讀過該檔，這是獨立於權限的檢查 |
| `Write` | 建立或覆寫檔案 |
| `Bash` | 在你的環境執行 shell 指令，每個指令是獨立的程序 |
| `Glob`、`Grep` | 依樣式找檔案、搜尋內容；在 macOS、Linux、WSL 預設不存在 |
| `WebFetch`、`WebSearch` | 抓取指定網址、做網頁搜尋 |
| `Agent` | 啟動有獨立 context 的 subagent；啟動本身不詢問權限，subagent 自己的呼叫照規則檢查 |
| **`Skill`** | **執行一個 skill**；若該 skill 設了 `allowed-tools`、`disallowed-tools` 或 `hooks`，或來自 MCP server，可能先詢問你核准 |
| `TaskCreate` 等 | 工作清單；`TodoWrite` 預設停用，改用 `TaskCreate`、`TaskGet`、`TaskList`、`TaskUpdate` |
| `ToolSearch` | 搜尋並載入「延後載入」的工具（啟用 tool search 時） |

頁面表格還列了更多工具（如 `AskUserQuestion`、`EnterPlanMode`、`NotebookEdit`、`Monitor` 等），本章不逐一列出。**要加自訂工具，官方的說法是連接 MCP server。**

**規則寫法**（【官方】tools-reference 頁面逐字）：「All of these accept the same rule format, `ToolName(specifier)`」，適用於 `permissions.allow` 與 `permissions.deny`、`--allowedTools` 與 `--disallowedTools` 旗標、Agent SDK 的對應選項，以及 **skill 的 `allowed-tools` frontmatter**。例：`Bash(npm run *)`、`Read(~/secrets/**)`、`Edit(/src/**)`、**`Skill(deploy *)`**、`Agent(Explore)`、`WebFetch(domain:example.com)`。

**Subagent 的工具**（【官方】逐字）：兩個欄位都沒設，繼承所有 subagent 可用的工具；只設 `tools`，只得到列出的；只設 `disallowedTools`，列出的不能用；**兩者都設，`disallowedTools` 優先**，同時列在兩邊的會被移除。

**MCP 工具與延後載入**：官方說自訂工具靠 MCP server；`ToolSearch` 會載入「延後載入」的工具。【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 整理的 Tool Search 預設把 MCP 工具定義延後載入以減少 context 消耗，可用 `ENABLE_TOOL_SEARCH` 調整。`mcp__<server>__<tool>` 這種命名在本次讀到的頁面沒有出現，沒有驗證。

### 75.3 Skill 與 Tool 在哪裡相交

![圖：一次 Skill 叫用裡的工具呼叫：skill 名稱與描述常駐；模型呼叫 Skill 工具，若 skill 設了 allowed-tools、disallowed-tools 或 hooks 或來自 MCP 可能先詢問核准；本文進入對話；模型依本文呼叫 Read、Edit、Bash 與 MCP 工具，每次呼叫都檢查權限規則；結果以 tool_result 回到 context；allowed-tools 只是預先放行，不限制可用工具](figures/agent-skill-tool-flow.svg)

1. **載入 skill 是一次工具呼叫**：模型呼叫 `Skill` 工具，本文才進對話（【官方】：skill 的本文只在用到時載入）。
2. **skill 的 `allowed-tools`**（【官方】skills 頁面摘要）：描述是「skill 被叫用後，Claude 能暫時免詢問使用的工具」；**沒列的工具，Claude 仍可呼叫，依你的權限設定**；這個放行在叫用該 skill 的那一輪結束後的下一則訊息就清除。換句話說，**它是預先放行，不是限制**。這與【本庫】第 30 節、[Claude-Context](Claude-Context.md) 的整理一致。
3. **`disallowed-tools`**（摘要）才是在 skill 作用期間拒絕指定的工具呼叫。
4. **MCP 來源的 skill 會忽略 `allowed-tools`、`disallowed-tools` 與 `hooks`**（【官方】skills 頁面逐字）。
5. **skill 的腳本是經 `Bash` 工具執行**（【推論】；第 19.1 節整理為「在 context 外執行」），所以受同樣的權限規則；沒有 skill 能繞過權限檢查的說法。
6. **對 skill 本身的規則**：`Skill(deploy *)` 這種寫法出現在 tools-reference 的規則表（逐字例子）；這修正了第 104.13 節「沒有在頁面上看到 `Skill(name *)`」的說法（第 104.13 節讀的是 settings 與 permissions 頁面，沒有開啟 tools-reference）。

### 75.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Tool | Skill |
|---|---|---|
| 適合放 | 要穩定重複的動作：讀寫檔、跑指令、查系統、呼叫 API | 有步驟的流程、檢查清單、領域知識、判斷準則 |
| 定義 | 名稱、說明、`input_schema` | `SKILL.md`（名稱、描述、本文）加附帶檔 |
| 由誰實作 | 內建（Claude Code）、你的程式、MCP server、Anthropic 的 server tools | 你寫 markdown，必要時附腳本 |
| 行為 | 程式碼決定，確定 | 模型詮釋，會變 |
| 呼叫 | 模型發出 `tool_use` | 你 `/名稱`，或模型呼叫 `Skill` 工具 |
| 進 context | 定義每次請求都計入；結果進對話 | 描述常駐；本文按需；壓縮後重新注入 |
| 常駐成本 | 工具定義（MCP 工具在 Claude Code 預設延後載入） | 每個 skill 一小段描述 |
| 權限 | 規則用工具名稱：`Tool(specifier)` | 管 skill 本身用 `Skill(...)`；管它做的動作要管底下的工具 |
| 能否保證行為 | 工具行為確定；是否呼叫、參數不確定 | 不能 |
| 失敗方式 | 選錯工具、參數錯、工具太多而誤選、結果過大 | 沒觸發、誤觸發、描述重疊、沒照做 |
| 寫法與除錯 | 看 `tool_use` 與 `tool_result`；`/context` 看佔用 | 調整描述；腳本可單獨測試 |

### 75.5 其他產品的對照

【整理】API 層的工具呼叫（定義、呼叫、結果）是通用做法，各家名稱不同；**OpenAI Codex 與其他產品的工具與 skill 對應，本次沒有查證**（【未驗證】）。MCP 工具見第 18 到 23 節；本庫的 Codex 整理見 [CodeX-CLI](CodeX-CLI.md)。

---

## 76. 怎麼選與搭配

![圖：Tool 還是 Skill：依需求選擇：要做一件事且行為固定用工具；只是教怎麼做用 Skill；有步驟且每步都用到工具用 Skill 寫步驟並用既有工具執行；要穩定可測可審計的動作寫成工具或腳本；要限制工具用 permissions deny 或 subagent 的 tools，不是 allowed-tools；想少按允許用 allowed-tools，它只是預先放行；工具太多佔 context 用 Tool Search；一定要發生用 hook](figures/agent-skill-tool-choose.svg)

### 76.1 一條簡單的分界

【整理】問兩個問題：

1. **這是一個「動作」，行為要固定、可測嗎？** 是：寫成工具（內建、MCP server，或你自己的程式）。
2. **還是在教「怎麼把事情安排好」？** 是：寫成 Skill，裡面用到的動作交給既有的工具。

### 76.2 腳本、工具與 Skill 怎麼取捨（【建議】）

| 情況 | 做法 | 理由 |
|---|---|---|
| 一次性的動作、只有你自己用 | 在 skill 附一支腳本，由 `Bash` 執行 | 不用架 server；但要審查腳本與權限 |
| 很多人、很多專案都要用的動作（查工單、查案件庫） | 做成 MCP server 的工具 | 行為確定、可測、可審計、可集中維護 |
| 動作需要額外的判斷與步驟 | Skill 寫步驟，動作交給工具 | 判斷留給模型，動作交給程式碼 |
| 只是說明規定 | CLAUDE.md 或 rule | 不需要工具，也不需要 skill |
| 要確保某個動作一定發生 | hook | 工具與 skill 都要等模型決定要不要用 |

### 76.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Skill 寫步驟，Tool 做動作** | skill 描述流程與判斷，每步用既有工具 | 排查 skill：先用 MCP 工具查案件，再用 `Read` 讀日誌，最後用 skill 的模板寫報告 |
| **Skill＋`allowed-tools`** | 常用、低風險的工具預先放行，減少詢問 | 只放行唯讀的指令；**不要**把它當成限制 |
| **權限規則管邊界** | `permissions.deny` 擋掉不該碰的路徑與指令 | 見第 69 到 73 節 |
| **Subagent 限制工具** | 用 `tools` 與 `disallowedTools` 給 subagent 最小工具集 | 見第 29 到 33 節 |
| **多人分工（你們的情境）** | 共用的動作放 MCP server 由專人維護；各專案的 skill 負責步驟 | 工具清單與描述的重疊也要整理（第 77.2 節） |

### 76.4 選擇時的取捨（【建議】）

- **工具越少越好**：每個工具定義都計入 input tokens（API）；Claude Code 對 MCP 工具預設延後載入，但名稱與描述仍有成本。
- **工具說明要寫清楚**：模型靠名稱與說明決定要不要呼叫；說明含糊或互相重疊，會選錯。
- **別用 skill 取代工具**：把查詢用文字寫成步驟，讓模型自己想辦法，會變成不穩定；固定的動作寫成工具。

---

## 77. 常見誤解與風險

### 77.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Skill 就是一種 tool」 | 載入 skill 經由 `Skill` 工具，但官方明說 skill 不新增工具；skill 的內容是指示，不是動作 |
| 「Skill 可以讓 Claude 多一項能力」 | 它只能指揮既有的工具；沒有的動作要靠工具（MCP） |
| 「`allowed-tools` 限制了 skill 能用的工具」 | 官方摘要：沒列的工具 Claude 仍可呼叫；它是預先放行。要限制用 `permissions.deny` 或 `disallowed-tools` |
| 「skill 的腳本不受權限管」 | 【推論】腳本經 `Bash` 執行，受權限規則；`Skill` 工具也可能先問你核准 |
| 「工具的行為是確定的，所以整體是確定的」 | 行為確定，但是否呼叫、傳什麼參數由模型決定 |
| 「工具多一點更保險」 | 每個定義都佔 context，也增加選錯的機會 |
| 「MCP skill 也能用 `allowed-tools` 預先放行」 | 官方逐字：MCP 來源的 skill 會忽略這些欄位 |
| 「Tool 與 Skill 擇一」 | 解決不同問題，常搭配（第 76.3 節） |

### 77.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **工具定義佔 context** | 每個工具定義都計入 input tokens；裝太多 MCP server 會很可觀 | 只裝必要的；用 Tool Search；`/context` 檢查佔用 |
| **選錯工具或參數** | 說明含糊、名稱相近或功能重疊 | 工具說明寫清楚；合併重複的工具 |
| **工具結果進 context** | 結果過大會佔空間；【推論】結果內容也可能含惡意指示（間接提示注入） | 限制輸出大小；把不可信內容視為資料 |
| **權限過寬** | 過度放行的 `allow` 或 skill 的 `allowed-tools` | 審查；底線用 deny、managed 設定 |
| **腳本風險** | skill 的腳本經 `Bash` 執行，第三方 skill 可能含惡意腳本 | 審查來源（第 22.2 節）；限制 `Bash` 規則 |
| **名稱衝突** | 【推論】不同 MCP server 的工具名稱相近 | 用 server 範圍的規則；整理清單 |
| **Skill 與工具說明互相矛盾** | 兩邊都是 context 裡的文字，沒有仲裁 | 步驟放 skill，動作說明放工具；定期整理 |

---

## 78. 與前面章節的關係，以及 Tool 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **ReAct（第 2.3 節）** | Action 對應 `tool_use`，Observation 對應 `tool_result` | 本文第 2.3 節；【官方】tool use 概覽 |
| **MCP（第 18 到 23 節）** | MCP 是提供工具的協定；官方的說法是自訂工具靠 MCP server | 本文第 19 節；【官方】tools-reference |
| **Subagent（第 29 到 33 節）** | `Agent` 是一個工具；subagent 的 `tools` 與 `disallowedTools` 決定它能用什麼 | 【官方】tools-reference |
| **Hook（第 34 到 38 節）** | hook 的 matcher 用工具名稱；阻擋型 hook 可以擋工具呼叫 | 【官方】tools-reference；【本庫】Claude-Code-CLI |
| **Command（第 59 到 63 節）** | 部分內建指令可經 `Skill` 工具叫用 | 本文第 60 節摘要 |
| **Settings（第 69 到 73 節）** | permissions 用工具名稱寫規則；deny、ask、allow 的評估順序 | 本文第 70.2 節 |
| **偵錯 Context** | 看工具定義與結果佔多少：`/context`；看實際送出的請求體 | [Context-Debugging](Context-Debugging.md) |

### 78.1 Tool 放在哪一類

前面的總表依「何時進 context」或「誰保證」排。**Tool 是「能力」這一層**，其他幾項多半是「指揮或管控這些能力」。【整理】

| | 角色 | 進 context | 能否保證行為 | 詳細說明 |
|---|---|---|---|---|
| **Tool（內建、MCP）** | 模型能做的動作 | 定義計入每次請求；結果進對話 | 行為確定；是否呼叫不確定 | 本章、第 18 到 23 節 |
| **Skill** | 教怎麼用工具的做法 | 描述常駐；本文按需 | 不能 | 第 18 到 23 節 |
| **Settings 的 permissions** | 管哪些工具呼叫能發生 | 不進 context | **能**（由程式執行） | 第 69 到 73 節 |
| **Hook** | 在工具呼叫前後做事或阻擋 | 輸出才進來 | 在可阻擋的事件上能 | 第 34 到 38 節 |
| **Subagent** | 有自己工具集與 context 的工作者 | 獨立 context | 不能 | 第 29 到 33 節 |

常見的組合（【推論】）：**動作由工具提供，步驟由 skill 描述，邊界由 permissions 與 hook 劃定；共用的工具放 MCP server，由專人維護。**

---

## 79. Skill 與 Prompt：一句話差異

![圖：Prompt 與 Skill 的對照：Prompt 分兩種，使用者 prompt 是你每輪輸入的一次性文字，system prompt 是 Claude Code 預設建好、不公開的基礎指示，第一次請求建好後重用，可以附加或取代，取代會丟掉工具指引與安全指示；Skill 是可重用的做法，名稱與描述常駐，本文以單一訊息進入對話，壓縮後重新附上有大小上限，可以用斜線名稱加參數叫用；分工是一次性用 prompt，重複的存成 skill](figures/agent-skill-prompt-compare.svg)

「Prompt」在這裡指兩種東西，要分開看：**使用者 prompt**（你每輪輸入的文字）與 **system prompt**（Claude Code 預設建好的基礎指示）。Skill 和它們一樣，**最後都是進到模型 context 的文字**；差別在「誰寫、寫幾次、什麼時候進來」。

| | **使用者 prompt** | **system prompt** | **Skill** |
|---|---|---|---|
| 一句話 | **這一次的需求**（做什麼） | **基礎指示**：角色、工具指引、安全指示 | **可重用的做法**（怎麼做） |
| 誰寫 | 你，每輪輸入 | Claude Code 預設；你可用旗標附加或取代 | 你或團隊寫成檔案 |
| 什麼時候進 context | 你送出的那一輪 | 對話第一次請求時建好，之後重用到壓縮 | 描述常駐；本文被叫用或描述符合時才進對話 |
| 可不可以重用 | 不會自己重用，要重新輸入 | 同一個 session 內重用 | 寫一次，重複叫用 |
| 能不能自訂 | 完全自己決定 | 旗標；完整內容不公開 | 完全自己決定 |
| 性質 | 你的要求 | 建議（模型照著做，不保證） | 建議（模型讀了再詮釋，結果會變） |

【官方】cli-reference 頁面（本次完整讀到）說，Claude Code 提供旗標自訂 system prompt；【官方】memory 頁面（完整讀到）說，**CLAUDE.md 是以 user message 傳在 system prompt 之後，不是 system prompt 的一部分**，要在 system prompt 層級放指示，用 `--append-system-prompt`。

【整理】三個對照軸：

- **一次與重複**：使用者 prompt 用完就沒了；Skill 是把「你第三次貼的同一份指示」存起來。
- **基礎與按需**：system prompt 是每次請求都在的底層；Skill 只有描述常駐，本文按需。
- **誰能改**：system prompt 你只能用旗標附加或取代，不能逐段編輯；Skill 與 prompt 內容完全由你決定。

---

## 80. 各自怎麼運作與逐項比較

### 80.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 80.2 Prompt 怎麼運作

**使用者 prompt**：就是你每輪輸入的文字。**以 `/名稱` 開頭時，Claude Code 直接執行該 skill**（【官方】skills 頁面逐字：「At the start of your message … Claude Code runs the skill directly」）；`/名稱` 後面的文字是參數，會替換 skill 本文裡的 `$ARGUMENTS`（逐字：「always expands to the full argument string as typed」）；沒有任何佔位符接收參數時，Claude Code 會在末尾附上 `ARGUMENTS: <值>`。

**Claude Code 的 system prompt**（【官方】cli-reference 與 memory 頁面）：

| 旗標 | 作用（頁面逐字） |
|---|---|
| `--system-prompt` | 「Replace the entire system prompt with custom text」，取代整個預設 |
| `--system-prompt-file` | 從檔案載入，取代預設 |
| `--append-system-prompt` | 「Append custom text to the end of the default system prompt」 |
| `--append-system-prompt-file` | 從檔案載入，附加到預設之後 |

- 頁面說共有五個旗標，且「All five work in both interactive and non-interactive modes」；本章只列逐字讀到的上面四個。
- **取代與附加的後果**（逐字）：取代「drops all of the default prompt, including tool guidance and safety instructions」，所以「you take responsibility for whatever your task still needs」；附加則「preserves the default tool guidance, safety instructions, and coding conventions」。可以把取代旗標與附加旗標一起用。
- **順序**：Claude 收到「預設 system prompt，接著是檔案內容，空一行後是行內附加的文字」。
- **只建一次**（逐字）：預設在對話的第一次請求時建好並記錄，之後的請求重用，直到壓縮；`--system-prompt-snapshot` 傳 `off` 才會每次請求重建（見 [Context-Debugging](Context-Debugging.md) §2.3）。
- **快取**：頁面說 `__SYSTEM_PROMPT_DYNAMIC_BOUNDARY__` 這條線以上的文字有自己的快取斷點；`--exclude-dynamic-system-prompt-sections` 把每個使用者不同的內容（如 auto memory 位置）移出 system prompt，在使用 `--system-prompt` 或 `--system-prompt-file` 時會被忽略。
- **不公開**：【官方】permissions 頁面（前一輪取得的逐字）寫「Claude Code's system prompt isn't published. To give Claude standing instructions, use `CLAUDE.md` files or the `--append-system-prompt` flag.」
- **頁面沒有說的**：用 `--system-prompt` 取代時，CLAUDE.md 是否還會載入。

**API 層的 system prompt**（【官方】Prompting best practices 頁面，約 8.4 萬字元，前約 4 萬字元逐字）：Messages API 的 `system` 參數；頁面只舉例（如 `"system": "You are a helpful coding assistant specializing in Python."`）並說「Setting a role in the system prompt focuses Claude's behavior and tone for your use case」。system 與使用者輪次內容的差別，這幾頁**沒有明說**。

### 80.3 Skill 本文怎麼進對話

![圖：一次請求裡，各種指示放在哪裡：第一層 system prompt 是 Claude Code 預設加上附加旗標的文字，第一次請求建好後重用；第二層是 CLAUDE.md 等專案指示，以 user message 傳在 system prompt 之後；第三層是對話，包含你的 prompt、工具結果與被叫用的 skill 本文；skill 本文以單一訊息進入，留在之後的回合，壓縮後重新附上，訊息角色官方沒有說明](figures/agent-skill-prompt-flow.svg)

【官方】skills 頁面（前約 8 萬字元逐字）：

- 渲染後的 `SKILL.md`「enters the conversation as a single message」；**頁面沒有說這則訊息的角色**。
- **留在之後的回合**：內容「stays there across later turns」，Claude Code 不會在之後的回合重新讀檔。
- **重複叫用**：內容相同，只加一則簡短提示說 skill 已載入；內容變了，才再附一次完整內容。
- **壓縮**：Claude Code 在摘要之後重新附上每個 skill 最近一次的叫用，各保留前 5,000 tokens，**合計共用 25,000 tokens**。
- 透過 Agent SDK 或 `claude -p` 時，只載入第一個 skill。

**這表示**（【整理】）：skill 本文進了對話就一直佔 context（每一行都是持續的成本）；壓縮後可能只留開頭，所以重要的規則要放在 `SKILL.md` 的最前面（頁面後段的疑難排解摘要也這樣建議）。

### 80.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | 使用者 prompt | system prompt | Skill |
|---|---|---|---|
| 適合放 | 這一輪的具體需求與資料 | 角色、整體工作方式、必須在 system 層級的規定 | 重複的流程、檢查清單、領域知識 |
| 誰決定 | 你 | Claude Code 與你的旗標 | 你叫用，或模型依描述 |
| 進 context | 送出的那一輪 | 第一次請求建好，之後重用 | 描述常駐；本文按需 |
| 重用 | 不會 | 同 session 內 | 會，寫一次重複用 |
| 持續性 | 留在對話歷史 | 到壓縮 | 留在對話；壓縮後重新附上，有上限 |
| 參數 | 不適用 | 不適用 | `/名稱 參數`，`$ARGUMENTS` |
| 訊息角色 | user | system（官方：預設不公開） | 官方沒有說明 |
| 成本 | 每輪的輸入 | 每次請求的底層成本 | 描述常駐；本文用到才付費 |
| 失敗方式 | 太長、含糊、前後矛盾 | 取代後丟掉工具指引與安全指示 | 沒觸發、誤觸發、描述重疊、壓縮後被截斷 |
| 能否保證行為 | 不能 | 不能 | 不能 |

### 80.5 其他產品的對照

【整理】Codex 等產品的 system prompt 自訂方式與 skill 載入細節，**本次沒有查證**（【未驗證】）；本庫的 Codex 整理見 [CodeX-CLI](CodeX-CLI.md)。API 層的 `system` 參數是通用做法，但各家的名稱與行為不同。

---

## 81. 怎麼選與搭配

![圖：Prompt 還是 Skill：依需求選擇：只做一次的需求直接寫在 prompt；同一份指示貼第三次存成 Skill；永遠要遵守的專案規定用 CLAUDE.md 或 rule；要在 system prompt 層級加規定用 append-system-prompt；要換掉整個預設用 system-prompt 但風險高；帶參數的固定流程用 skill 加參數；長篇參考資料放 skill 附帶檔；一定要發生用 hook 或權限設定](figures/agent-skill-prompt-choose.svg)

### 81.1 官方的經驗法則

【本庫】[Claude-Context](Claude-Context.md) §6.4（✅）：

| 觸發情況 | 該加什麼 |
|---|---|
| Claude 同一個慣例或指令錯了兩次 | 寫進 CLAUDE.md |
| 你第三次把同一份流程貼進對話 | 存成 skill |
| 想讓某件事每次都發生，不必開口要求 | 寫成 hook |

【官方】skills 頁面（逐字）也這樣說：當你一直把同樣的指示、檢查清單或多步驟流程貼進對話，就建立 skill。

### 81.2 把反覆貼的 prompt 變成 Skill（【建議】）

1. **找出重複**：同一份文字你貼了第二、三次。
2. **拆出變動的部分**：每次不同的（例如 issue 編號）改成參數 `$ARGUMENTS`。
3. **寫清楚描述**：模型靠描述決定要不要載入，描述要寫「什麼時候用」。
4. **重要的放最前面**：壓縮後可能只留開頭。
5. **只放 prompt 裡真正重複的**：一次性的資料與判斷，留在使用者 prompt。

### 81.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Prompt 說這次要什麼，Skill 說怎麼做** | `/review 123`：skill 有固定流程，參數是這次的對象 | 每次只需輸入 issue 編號 |
| **CLAUDE.md 放永遠要遵守的，Skill 放按需的** | 見第 46 節 | |
| **`--append-system-prompt` 用在腳本與 CI** | 在非互動執行時固定加上規定，保留預設的工具指引 | 例如固定輸出格式；**不放機密** |
| **權限與 hook 保證邊界** | prompt 與 skill 都只是請求 | 見第 34 到 38 節、第 69 到 73 節 |
| **多人分工（你們的情境）** | 共用流程做成 skill，各專案的規定放各自的 CLAUDE.md 或 rules；不要在系統層級硬塞 | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 81.4 選擇時的取捨（【建議】）

- **優先附加，少用取代**：取代會丟掉預設的工具指引與安全指示，要自己補齊；官方明說這是你的責任。
- **system prompt 層級的規定要少**：它每次請求都在，也不容易檢視；多數規定放 CLAUDE.md 或 rule 就夠。
- **別把一次性資料寫進 skill**：skill 本文進了對話就一直佔 context。
- **別指望 skill 內容壓過你的 prompt**：官方沒有說明 skill 訊息的角色，所以不能斷言誰優先。

---

## 82. 常見誤解與風險

### 82.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「CLAUDE.md 是 system prompt 的一部分」 | 官方逐字：以 user message 傳在 system prompt 之後，不是 system prompt 的一部分 |
| 「Skill 本文會變成 system prompt」 | 官方只說以單一訊息進入對話，沒有說角色；不能斷言它是 system 層級 |
| 「可以把 system prompt 完整看到、逐段編輯」 | 官方說不公開；你只能用旗標附加或取代 |
| 「用 `--system-prompt` 只是換個說法」 | 取代會丟掉預設的工具指引與安全指示 |
| 「用了 `--system-prompt`，CLAUDE.md 還是會載入」 | 頁面沒有說；不要假設，要實測 |
| 「改了旗標，對話中途就生效」 | 預設 system prompt 在第一次請求建好並重用到壓縮 |
| 「Skill 比我的 prompt 更有權威」 | 官方沒有說明；不能斷言 |
| 「Skill 載入後會每輪重新讀檔」 | 不會；內容留在對話，不重新讀檔 |
| 「Prompt 與 Skill 擇一」 | 解決不同問題，常搭配（第 81.3 節） |

### 82.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **取代 system prompt 後缺指引** | 丟掉預設的工具指引與安全指示 | 優先用附加；真要取代就自己補齊並測試 |
| **機密放進 system prompt 旗標** | 【推論】旗標會留在指令歷史與程序參數裡 | 不放金鑰與個人資料 |
| **skill 本文長期佔 context** | 進了對話就留著；多次叫用累加（內容變了才再附） | 精簡；重要的放最前面 |
| **壓縮後被截斷** | 每個 skill 只保留前 5,000 tokens，合計 25,000 | 長文件拆成附帶檔 |
| **參數注入** | 【推論】`$ARGUMENTS` 是你輸入的原文，會被代入 skill 本文 | 不信任的內容不要直接當參數；skill 內避免把參數接到 shell（見第 60 節） |
| **prompt 與 skill 互相矛盾** | 兩邊都是 context，沒有仲裁 | 步驟放 skill，這次的需求放 prompt |
| **以為 system 層級一定優先** | 官方沒有說模型如何權衡各層 | 重要的規定同時用權限與 hook 保證 |

---

## 83. 與前面章節的關係，以及 Prompt 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **CLAUDE.md（第 44 到 48 節）** | 以 user message 傳在 system prompt 之後；要在 system 層級用 `--append-system-prompt` | 【官方】memory 頁面 |
| **Command（第 59 到 63 節）** | 以 `/名稱` 開頭的輸入會直接執行 skill；`$ARGUMENTS` | 本文第 80.2 節；【官方】skills 頁面 |
| **Rule（第 64 到 68 節）** | rule 也是 context 裡的指示文字，不是 system prompt | 本文第 64 節 |
| **Settings（第 69 到 73 節）** | 權限由程式強制，prompt 與 skill 不行 | 本文第 69 節 |
| **Tool（第 74 到 78 節）** | skill 本文經 `Skill` 工具進對話；工具結果也進對話 | 本文第 75.3 節 |
| **偵錯 Context** | 看實際送出的 system prompt 與請求體：OTel、proxy、`--system-prompt-snapshot` | [Context-Debugging](Context-Debugging.md) |

### 83.1 Prompt 放在哪一類

前面的總表依「何時進 context」或「誰保證」排。**Prompt 是最底層的一層**：其他幾項最後都是變成 context 裡的文字或動作。【整理】

| | 位置與時機 | 誰寫 | 能否保證行為 | 詳細說明 |
|---|---|---|---|---|
| **system prompt** | 第一次請求建好，之後重用 | Claude Code 預設，加你的旗標 | 不能 | 本章 |
| **CLAUDE.md、Rule** | user message，在 system prompt 之後 | 你 | 不能 | 第 44 到 48 節、第 64 到 68 節 |
| **使用者 prompt** | 你送出的那一輪 | 你 | 不能 | 本章 |
| **Skill** | 描述常駐；本文以單一訊息按需進對話 | 你或團隊 | 不能 | 第 18 到 23 節 |
| **Settings、Hook** | 在 context 外由程式執行 | 你或組織 | 能（permissions、可阻擋的 hook） | 第 34 到 38 節、第 69 到 73 節 |

常見的組合（【推論】）：**一次性的需求寫在 prompt，重複的流程存成 skill，永遠要遵守的放 CLAUDE.md；system 層級只做必要的附加；邊界交給 permissions 與 hook。**

---

## 84. Skill 與 Agent：一句話差異

![圖：Agent 與 Skill 的對照：Agent 是整個迴圈，模型加工具加 harness，模型決定下一步，呼叫工具或結束，結果回饋，重複到沒有工具呼叫，有迴圈、能行動、會花錢，可設最大回合數與預算；Skill 是它讀的做法，載入後進 context 影響下一步，沒有迴圈、不決定下一步、不能自己行動；Agent 是整體，Skill 是它可以載入的一種內容，agent 不需要 skill 也能跑](figures/agent-skill-agent-compare.svg)

前面的比較多半是「Skill 與某個機制」。這一組把鏡頭拉遠：**Agent 是整個會自己跑迴圈的系統，Skill 是它可以讀的一種內容**。第 29 到 33 節比的是 Subagent（Agent 的一種用法）；這裡比的是 Agent 整體。

| | **Agent（整體）** | **Skill** |
|---|---|---|
| 一句話 | **整個迴圈**：模型加工具加 harness，自己決定下一步 | **一份做法**：agent 可以載入的指示 |
| 有沒有迴圈 | 有：決定、呼叫工具、結果回饋，重複 | 沒有 |
| 誰決定下一步 | **模型** | 不決定；只是被模型讀到、影響決定 |
| 能不能行動 | 能（靠工具） | 不能；要靠 agent 的工具 |
| 怎麼結束 | 模型的輸出沒有工具呼叫時結束；可用最大回合數與預算限制 | 沒有「結束」；載入後留在對話 |
| 成本 | 每個回合都花 token 與時間 | 描述常駐；本文用到才付費 |
| 沒有對方行不行 | **不需要 skill 也能跑**（只靠工具與提示） | 不能獨立運作，要有 agent 來讀 |

【官方】Anthropic〈Building effective agents〉（本次完整讀到，2024-12 的文章，頁面註明工具環境已有變化）的定義：

> Agents … are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks.

而工作流程是「LLMs and tools are orchestrated through predefined code paths」。第 8.1 節已整理這組區分。Anthropic 的另一篇文章說 skill 的作用是「transforming general-purpose agents into specialized agents」（見第 85.3 節）。

【整理】三個對照軸：

- **整體與零件**：Agent 是跑起來的系統；Skill 是它的零件之一，和工具、記憶、提示是同一層的東西。
- **誰決定下一步**：永遠是模型；skill 只是讓模型的決定更貼近你們的做法。
- **Skill 不是小 agent**：它沒有自己的迴圈、工具與 context；有這些的是 subagent（第 29 到 33 節）。

---

## 85. 各自怎麼運作與逐項比較

### 85.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 85.2 Agent 怎麼運作

**Claude Code 的迴圈**（【官方】how Claude Code works 頁面，本次完整讀到，逐字）：

- 階段：「it works through three phases: **gather context**, **take action**, and **verify results**. These phases blend together.」
- 組成：「The agentic loop is powered by two components: models that reason and tools that act.」「Tools are what make Claude Code agentic. Without tools, Claude can only respond with text.」
- 回饋：「Each tool use returns information that feeds back into the loop, informing Claude's next decision.」
- **harness**：「Claude Code is the layer around the model that provides the tools and manages the context the model sees. This surrounding layer is what the term agentic harness refers to.」頁面還說，文中「Claude chooses」或「decides」指的是**模型**。
- 檢查點：Claude Code 會替它編輯的檔案做快照，可以還原；**影響遠端系統（資料庫、API、部署）的動作無法做檢查點**。

**Agent SDK 的迴圈**（【官方】agent-loop 頁面，本次完整讀到，逐字；網址由 platform.claude.com 轉到 code.claude.com）：

- 迴圈：「the SDK runs the same execution loop that powers Claude Code: Claude evaluates your prompt, calls tools to take action, receives the results, and repeats until the task is complete.」
- **回合（turn）**：「one pass through the loop: Claude produces output, and if it includes tool calls, the SDK executes them and the results feed back to Claude automatically.」
- **結束條件**：「Turns continue until Claude produces output with no tool calls」。
- **上限**：`max_turns`／`maxTurns` 限制回合數（計入每個有工具呼叫的回合，再加最後純文字的一個回合），超過會以 `error_max_turns` 結束；`max_budget_usd`／`maxBudgetUsd` 限制預估花費；沒有設，「the loop runs until Claude finishes on its own」。
- **訊息串流**：`SystemMessage`、`AssistantMessage`、`UserMessage`（每次工具執行後帶著結果）、`StreamEvent`、`ResultMessage`（標記迴圈結束）；結果有 `success`、`error_max_turns`、`error_max_budget_usd`、`error_during_execution` 等子類型。
- **context**：「It does not reset between turns within a session.」滿了，SDK 自動壓縮較舊的歷史並送出 `compact_boundary`。

**什麼是 agent**（【官方】〈Building effective agents〉）：agent 是「typically just LLMs using tools based on environmental feedback in a loop」，適合「open-ended problems where it's difficult or impossible to predict the required number of steps」；基本建構單元是「an LLM enhanced with augmentations such as retrieval, tools, and memory」（augmented LLM）；建議「finding the simplest solution possible, and only increasing complexity when needed」。

### 85.3 Skill 怎麼接上 Agent

![圖：Skill 在 Agent 迴圈的哪裡進來：session 開始載入 system prompt、CLAUDE.md 與 skill 的名稱描述；你的 prompt 進來；迴圈中模型決定下一步、執行工具、結果回饋；Skill 透過 Skill 工具進入，本文留在對話影響後面每個回合，不改變迴圈本身；輸出沒有工具呼叫時結束，可用最大回合數與預算限制](figures/agent-skill-agent-flow.svg)

**在 Agent SDK 裡**（【官方】skills 頁面，本次完整讀到，逐字）：

- **以檔案存在**：「you create each skill as a `SKILL.md` file in its own directory」；**SDK 沒有以程式註冊 skill 的 API**，與 subagent 可以用 `agents` 選項定義不同。
- **從檔案系統載入**：由 `settingSources`（Python 為 `setting_sources`）決定；預設會載入使用者與專案來源，所以 `~/.claude/skills/`、`<cwd>/.claude/skills/` 及到 repo 根目錄的上層都可用。
- **自動發現**：啟動時發現 skill 的中繼資料，「loads the full content when Claude invokes the skill」；agent-loop 頁面也說 skill 描述在 session 開始時載入，完整內容只在叫用時載入。
- **兩種叫用**：模型依 context 自己決定，或你在 prompt 裡送 `/<name>` 直接叫用。
- **限定哪些 skill**：`skills` 選項可傳名稱清單、`"all"` 或 `[]`；若同時傳 `tools` 清單，要包含 `"Skill"` 才能叫用。
- **預先放行不是限制**：SDK 的 `allowedTools`「pre-approves the named tools rather than restricting the others」；與第 75.3 節一致。
- **確認載入了哪些**：串流開頭的 `init` 系統訊息有 `skills` 陣列。

**Anthropic 對兩者關係的描述**（【官方】〈Equipping agents for the real world with Agent Skills〉，2025-10-16，本次完整讀到，逐字）：

- 「Skills extend Claude's capabilities by packaging your expertise into composable resources for Claude, transforming general-purpose agents into specialized agents that fit your needs.」
- **漸進式揭露**（progressive disclosure）：啟動時，agent 把每個已安裝 skill 的 `name` 與 `description` 預先載入（文章寫成「into its system prompt」）；認為相關時才讀完整的 `SKILL.md`；附帶檔再按需讀取。
- skill 可以包含程式碼，供 Claude「execute as tools at its discretion」。

**要注意兩種說法**（【整理】）：文章說描述載入「its system prompt」；而第 80.2 節整理的 Claude Code 文件只說 skill 描述常駐、CLAUDE.md 是以 user message 傳送，**沒有說 skill 描述放在哪一層**。兩者不一定衝突（文章是通則，Claude Code 的細節可能不同），我不斷言。

### 85.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Agent（整體） | Skill |
|---|---|---|
| 是什麼 | 模型、工具與 harness 組成的迴圈 | 一份指示（markdown 加附帶檔） |
| 誰決定下一步 | 模型 | 不決定 |
| 行動能力 | 有（工具） | 無；要靠 agent 的工具 |
| 進 context | 每個回合累加；壓縮後摘要 | 描述常駐；本文按需；壓縮後重新附上，有上限 |
| 結束 | 輸出沒有工具呼叫；或達最大回合數、預算 | 無 |
| 成本 | 每回合的 token 與時間，可設上限 | 描述常駐；本文用到才付費 |
| 載入方式 | 由你啟動（互動或 SDK） | 檔案系統；SDK 沒有程式註冊 API |
| 可預測性 | 低：路徑由模型決定 | 載入不確定；照做不確定 |
| 失敗方式 | 迴圈不收斂、成本失控、工具誤用、context 被塞滿 | 沒觸發、誤觸發、描述重疊、沒照做 |
| 能否保證行為 | 不能（要靠 permissions 與 hook） | 不能 |
| 寫法與除錯 | 看訊息串流與逐字稿；`/context` | 調整描述；腳本可單獨測試 |

### 85.5 其他產品的對照

【整理】Anthropic 的定義是通則（「agentic systems」）；**OpenAI Codex、其他框架（如 LangGraph、n8n）如何對應 skill，本次沒有查證**（【未驗證】）。框架的比較見 [AI-Agent-Frameworks](AI-Agent-Frameworks.md)；本庫的 Codex 整理見 [CodeX-Agent](CodeX-Agent.md)。

---

## 86. 怎麼選與搭配

![圖：Agent 與 Skill：怎麼選與搭配：步驟能事先寫死用工作流程或程式碼；步驟不確定用 agent 迴圈；要讓同一個 agent 懂公司的做法用 Skill；某類任務要獨立 context 或不同工具用 subagent；skill 越來越多描述重疊要整理或拆成專門的 subagent；要限制成本與步數用最大回合數與預算；要限制能做的事用 permissions；一定要發生用 hook](figures/agent-skill-agent-choose.svg)

### 86.1 先決定要不要 Agent

【官方】〈Building effective agents〉（逐字）：「workflows offer predictability and consistency for well-defined tasks, whereas agents are the better option when flexibility and model-driven decision-making are needed at scale.」

【整理】所以順序是：

1. **步驟能事先寫死、要可預測**：用工作流程或程式碼（第 8 節、第 54 到 58 節），不要用自由的 agent 迴圈。
2. **步驟不確定、要邊做邊調整**：用 agent 迴圈（第 1 到 10 節）。
3. **agent 已經有了，要讓它懂你們的做法**：才輪到 Skill。

### 86.2 一個 agent 掛很多 skill，還是很多專門 agent（【建議】）

| 情況 | 做法 | 理由 |
|---|---|---|
| 一般的團隊流程（審查、發版、排查） | **同一個 agent 加 skill** | 描述常駐的成本小，載入時才付費 |
| skill 越來越多、描述互相重疊 | 先整理合併；仍不行再按領域拆成專門的 subagent | 描述共用 context 預算；重疊會誤觸發（第 22 節） |
| 某類任務需要不同的工具、權限或獨立 context | 專門的 subagent，各自設定工具 | 見第 29 到 33 節 |
| 要平行處理很多單位 | Workflow 或多個 subagent | 見第 54 到 58 節 |

### 86.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **Agent＋Skill** | 通用的 agent 加上你們的 skill，專門化 | 同一個 Claude Code，載入公司的審查 skill |
| **Agent＋Skill＋Tool** | skill 寫步驟，工具做動作 | 見第 74 到 78 節 |
| **Agent＋上限** | SDK 或腳本裡設最大回合數與預算 | 避免迴圈不收斂 |
| **Agent＋權限與 hook** | 邊界交給程式 | 見第 34 到 38 節、第 69 到 73 節 |
| **多人分工（你們的情境）** | 共用的做法做成 skill，各專案負責人各自維護；用 `init` 訊息的 `skills` 陣列與 `/context` 確認實際載入了誰的 | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 86.4 選擇時的取捨（【建議】）

- **最簡單的能用就好**：官方建議從簡單開始；能用單次呼叫加檢索解決的，不需要 agent。
- **Agent 越自由，越需要上限與邊界**：路徑由模型決定，成本與風險也隨之不確定。
- **Skill 解決的是「做法對不對」，不是「迴圈跑得順不順」**：迴圈不收斂、工具選錯，要從工具、提示與上限下手。
- **別為每個流程都做一個 agent**：多數情況，同一個 agent 加不同 skill 就夠。

---

## 87. 常見誤解與風險

### 87.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Skill 就是一個小 agent」 | Skill 沒有迴圈、工具與 context；它是 agent 載入的一份指示。有獨立 context 與工具的是 subagent |
| 「沒有 skill，agent 就不能工作」 | agent 只靠模型與工具就能跑；skill 是專門化的方式之一 |
| 「載入 skill 後，agent 會照它的步驟一路執行」 | 每一步仍由模型決定；skill 只是影響決定，不保證照做（要固定流程用 workflow） |
| 「Skill 能讓 agent 多一項能力」 | 它只能指揮既有的工具（第 77.1 節） |
| 「SDK 可以用程式碼註冊 skill」 | 官方：沒有程式註冊 API，skill 是磁碟上的檔案；subagent 才可以用 `agents` 選項定義 |
| 「SDK 預設不會載入 skill」 | 官方：預設載入使用者與專案來源；用 `settingSources` 控制 |
| 「agent 越自主越好」 | 官方建議從簡單開始；自主換來的是不可預測與成本 |
| 「`allowedTools` 限制了 agent 能用的工具」 | 官方：它預先放行，不限制其他工具 |
| 「Skill 與 Agent 擇一」 | 層次不同，常搭配（第 86.3 節） |

### 87.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **迴圈不收斂、成本失控** | 沒設上限時，迴圈跑到模型自己完成 | 設最大回合數與預算；監控花費 |
| **context 被塞滿** | context 在回合之間不重設；skill 本文進了就留著 | 精簡 skill；重要的放最前面；用 subagent 隔離大量輸出 |
| **壓縮後 skill 被截斷** | 重新附上每個只保留前 5,000 tokens | 長文件拆成附帶檔 |
| **工具誤用** | 模型決定呼叫什麼與傳什麼參數 | 工具說明寫清楚；權限規則限制邊界 |
| **無法還原的動作** | 官方：影響遠端系統的動作無法做檢查點 | 這類動作放進 permissions 的詢問或拒絕 |
| **第三方 skill 或外來 repo 的指示** | 載入後影響 agent 的每個決定 | 審查來源（第 22.2 節） |
| **多個 skill 互相矛盾** | 都是 context 裡的指示，沒有仲裁 | 整理；分工寫清楚 |
| **以為 skill 能保證流程** | 載入不確定、照做不確定 | 一定要發生的用 hook；固定流程用 workflow |

---

## 88. 與前面章節的關係，以及 Agent 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **運作模式（第 1 到 10 節）** | agent 迴圈就是 ReAct 一類的模式；第 8.1 節區分 workflow 與 agent | 本文第 8.1 節；【官方】〈Building effective agents〉 |
| **記憶規劃（第 11 到 17 節）** | augmented LLM 的三個擴充是檢索、工具與記憶；skill 可視為程序性記憶（【推論】） | 本文第 12.2 節；【官方】 |
| **Skill 與 MCP、RAG（第 18 到 28 節）** | MCP 與 RAG 是給 agent 的工具與檢索；skill 是做法 | 本文第 23 節 |
| **Subagent（第 29 到 33 節）** | 有獨立 context 與工具的 agent；Agent 工具啟動它 | 本文第 75.2 節 |
| **Hook、Settings（第 34 到 38 節、第 69 到 73 節）** | 在迴圈外由程式強制邊界 | 本文第 70.2 節 |
| **Workflow（第 54 到 58 節）** | 腳本決定下一步的另一種組合；與自由的 agent 迴圈相對 | 本文第 54 節 |
| **Tool、Prompt（第 74 到 83 節）** | 迴圈的另外兩個構成：能做的事與基礎指示 | 本文第 74、79 節 |
| **偵錯 Context** | 看迴圈每一回合實際送了什麼 | [Context-Debugging](Context-Debugging.md) |

### 88.1 Agent 放在哪一層

前面的總表依「何時進 context」或「誰保證」排。**Agent 是它們的總和跑起來的結果**：其餘每一項，都是迴圈裡的一個零件或一道邊界。【整理】

| 層 | 是什麼 | 詳細說明 |
|---|---|---|
| **迴圈（Agent）** | 模型決定、工具執行、結果回饋，重複到沒有工具呼叫 | 本章、第 1 到 10 節 |
| **模型** | 決定下一步的是它 | [Claude-Model](Claude-Model.md) |
| **工具與 MCP** | 能做的事 | 第 74 到 78 節、第 18 到 23 節 |
| **Prompt 與 CLAUDE.md、Rule** | 基礎指示與永遠要遵守的規定 | 第 79 到 83 節、第 44 到 48 節、第 64 到 68 節 |
| **Skill** | 按需載入的做法 | 第 18 到 23 節 |
| **記憶與 RAG** | 跨回合與外部的知識 | 第 11 到 17 節、第 24 到 28 節 |
| **Subagent、Workflow** | 把迴圈拆開或交給腳本編排 | 第 29 到 33 節、第 54 到 58 節 |
| **Settings 與 Hook** | 迴圈外由程式強制的邊界 | 第 34 到 38 節、第 69 到 73 節 |

常見的組合（【推論】）：**用最簡單的迴圈；工具提供能力，skill 提供做法，CLAUDE.md 與 rules 放規定；邊界交給 permissions 與 hook，成本交給回合數與預算；需要隔離或平行時才拆成 subagent 或 workflow。**

---

## 89. Skill 與 Model：一句話差異

![圖：Model 與 Skill 的對照：Model 是迴圈裡決定下一步的大腦，能力、成本與 context window 因模型而異，換了模型同一份 skill 的效果會變；Skill 是模型的外掛，官方說 skills act as additions to models，效果取決於底下的模型，要在每個會用的模型上測試；官方的測試問題是 Haiku 指引夠不夠、Sonnet 清楚且精簡嗎、Opus 有沒有過度說明](figures/agent-skill-model-compare.svg)

第 84 到 88 節說 Agent 的迴圈是「模型決定下一步、工具執行、結果回饋」。這一組單獨看**迴圈裡的那個大腦（Model）**：**同一份 Skill，換一個模型，效果可能不同**。所以這一組比的不是「選哪個產品」，而是「**Skill 要求模型有多少能力**」。

| | **Model** | **Skill** |
|---|---|---|
| 一句話 | **決定做得到多好**：能力、成本、context window | **決定做法對不對**：模型讀的指示 |
| 是什麼 | 模型本身（如 Opus、Sonnet、Haiku） | 一份指示（markdown 加附帶檔） |
| 誰選 | 你（`/model`、`--model` 等）；subagent 與 skill 可各自指定 | 你寫；你叫用或模型依描述載入 |
| 換掉對方會怎樣 | 同一份 skill 的效果可能不同 | 同一個模型，改了 skill，表現也不同 |
| 成本 | 每個回合的 token 單價因模型而異 | 描述常駐；本文用到才付費 |
| 能否保證行為 | 不能 | 不能 |

【官方】Anthropic 的 skill 撰寫最佳實務（platform.claude.com，本次完整讀到，約 4.7 萬字元，逐字）：

> Skills act as additions to models, so effectiveness depends on the underlying model. Test your Skill with all the models you plan to use it with.

【整理】三個對照軸：

- **能力與做法**：Model 決定「能做到多好」，Skill 決定「方向對不對」；兩者互相影響，不能只調一邊。
- **外掛與本體**：Skill 是附在模型上的；**不能假設寫好一次就到處有效**。
- **成本**：換成較強的模型，每個回合單價更高；較弱的模型單價低，但 skill 可能要寫得更詳細（第 91 節）。

**本章不涵蓋模型本身的規格與價格**：見 [Claude-Model](Claude-Model.md)（該文件的資料快取日期是 2026-10-06，請以官方現行頁面為準）。

---

## 90. 各自怎麼運作與逐項比較

### 90.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 90.2 Model 在 Claude Code 怎麼選

【官方】model-config 頁面（本次有開啟，約 14.5 萬字元，前約 4 萬字元逐字，其餘為摘要）：

**別名**（逐字，Anthropic API 上的對應）：

| 別名 | 頁面說明 |
|---|---|
| `default` | 回到你帳號的執行期預設 |
| `opus`（`best` 同） | 「the recommended starting point for most coding and other complex, multi-step work」；目前對應 Opus 5.5 |
| `sonnet` | 「suits lighter, well-scoped tasks」；對應 Sonnet 5.5 |
| `haiku` | 「fast and efficient … for simple tasks」；對應 Haiku 5.5 |
| `fable` | 「for your hardest and longest-running tasks」 |
| `sonnet[1m]`、`opus[1m]` | 1 百萬 token 的 context window |
| `opusplan` | 規劃模式用 `opus`，之後切到 `sonnet` 執行 |

在 AWS Bedrock 上別名的對應不同（如 `sonnet` 對應 Sonnet 4.5）；**別名會隨版本更新指向新模型**，所以不要把「`sonnet` 是哪一版」寫死。

**設定模型的優先序**（逐字，由高到低）：

1. session 中用 `/model <alias|name>`
2. 啟動時 `claude --model <alias|name>`
3. 環境變數 `ANTHROPIC_MODEL`
4. 設定檔的 `model` 欄位
5. 新 session 的預設 `ANTHROPIC_DEFAULT_MODEL`（需要 v2.1.236 以上）

`/model` 會把你的選擇存成新 session 的預設（寫進使用者設定的 `model`）；`--model` 與 `ANTHROPIC_MODEL` 只管你啟動的那一個 session。

**管理員限制**（逐字）：`availableModels`（managed 或 policy 設定）限制使用者能選的模型，**涵蓋 skill 與指令的 `model` frontmatter，以及 subagent 的 `model` 欄位與 `CLAUDE_CODE_SUBAGENT_MODEL`**；skill 的覆寫被擋下時，「the skill or command runs on the session model」。

**effort 等級**（摘要，我沒有讀到逐字）：`/effort` 設定推理投入程度（`low`、`medium`、`high`、`xhigh`、`max`，可用的等級依模型而定）；優先序是環境變數 `CLAUDE_CODE_EFFORT_LEVEL`、session 中選的、`--effort`、設定檔、模型預設。細節請以現行官方頁面為準。

### 90.3 Skill 怎麼依賴或影響模型

![圖：一個回合用哪個模型：session 的模型優先序是 model 指令、model 旗標、ANTHROPIC_MODEL、設定檔 model 欄位、ANTHROPIC_DEFAULT_MODEL；skill 的 model 欄位是你用斜線名稱叫用的那個回合的模型，被 availableModels 擋下就用 session 模型，MCP 來源的 skill 忽略；context 設為 fork 時是 subagent 的模型；subagent 的順序是叫用時的參數、定義裡的欄位、環境變數、主對話的模型](figures/agent-skill-model-flow.svg)

**Skill 的 `model` 與 `effort` 欄位**（【官方】skills 頁面；約 11 萬字元，**這兩個欄位在只有摘要的後段，不是逐字**）：

- `model`（摘要）：「Model for the turn when you run this skill with `/name`.」接受 `/model` 的值，或 `inherit`（沿用目前的模型）；**Claude 自己叫用這個 skill 時，session 保持原模型**。搭配 `context: fork` 時，是被分出去的 subagent 的模型。
- `effort`（摘要）：覆寫 session 的 effort 等級，到這個回合結束；不能覆寫 `CLAUDE_CODE_EFFORT_LEVEL` 環境變數。
- 這兩個欄位在**來自 MCP 的 skill 會被忽略**；也不在 Agent Skills 規格的六個欄位裡（上傳 claude.ai 或 Skills API 的 skill 不收）。
- `context: fork` 的 skill 在 subagent 裡跑，**看不到你的對話歷史**（摘要）。

**Subagent 的模型**（【官方】sub-agents 頁面，約 11.4 萬字元，前約 4 萬字元逐字，`model` 欄位與順序都在逐字部分）：

- `model` 欄位的值：`sonnet`、`opus`、`haiku`、`fable`、完整模型 ID（如 `claude-opus-5-5`），或 `inherit`。
- 順序（逐字，取第一個有設的）：叫用時的 `model` 參數、定義裡的 `model`（含 `inherit`）、`CLAUDE_CODE_SUBAGENT_MODEL` 環境變數、主對話的模型。
- 沒設時，subagent「runs on the same model as the conversation that starts it」；內建的 Explore、Plan、general-purpose 都沿用父對話的模型，`claude-code-guide` 是 Haiku，`statusline-setup` 是 Sonnet。
- 要全部固定：`CLAUDE_CODE_SUBAGENT_MODEL` 加 `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`（需要 v2.1.257 以上）。

**官方對「skill 要寫多細」的說法**（【官方】skill 撰寫最佳實務，逐字）：

- **測試**：「Test with all models you plan to use」。三個問題：Haiku「Does the Skill provide enough guidance?」、Sonnet「Is the Skill clear and efficient?」、Opus「Does the Skill avoid over-explaining?」；並且「What works perfectly for Opus might need more detail for Haiku.」
- **簡潔**：預設假設「Claude is already very smart」，「Only add context Claude doesn't already have.」
- **自由度**：「Match the level of specificity to the task's fragility and variability.」高自由度（多種做法都行）用文字指示；中自由度（有偏好的模式）用偽代碼或帶參數的腳本；低自由度（操作脆弱、容易出錯）用具體的腳本。類比：兩側是懸崖的窄橋只有一條安全的路，開闊的草地有許多路可走。
- **長度**：`SKILL.md` 本文「under 500 lines」，接近時拆成別的檔案。
- **描述**：用第三人稱，要寫「做什麼」與「什麼時候用」，上限 1,024 字元。

### 90.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Model | Skill |
|---|---|---|
| 是什麼 | 模型本身 | 模型讀的指示 |
| 能力的來源 | 訓練與規模 | 你寫的做法與附帶檔 |
| 選擇方式 | `/model`、`--model`、環境變數、設定檔；subagent 與 skill 可各自指定 | 檔案存在；你叫用或模型依描述 |
| 對方變了 | 換模型，skill 效果可能變 | 改 skill，同一模型表現會變 |
| 成本 | 因模型而異（見 Claude-Model） | 描述常駐；本文用到才付費 |
| 管理員限制 | `availableModels` | managed 設定、plugin 強制啟用等 |
| 失敗方式 | 能力不足、推理錯、context 不夠 | 指引不夠細、過度說明、描述重疊 |
| 能否保證行為 | 不能 | 不能 |
| 怎麼驗證 | 在你的任務上比較 | 在每個會用的模型上測 |

### 90.5 其他產品的對照

【整理】Codex 等產品怎麼選模型、skill 有沒有對應的模型欄位，**本次沒有查證**（【未驗證】）；本庫的 Codex 整理見 [CodeX-CLI](CodeX-CLI.md)，OpenAI 模型見 [OpenAI-Model](OpenAI-Model.md)。

---

## 91. 怎麼選與搭配

![圖：Model 與 Skill：怎麼選與搭配：skill 要在每個會用的模型上測；步驟脆弱用低自由度；多條路都行用高自由度；skill 越寫越長只加 Claude 不知道的；簡單工作用 subagent 設 haiku；規劃強執行便宜用 opusplan；某 skill 要更強推理設 model 或 effort；管理員用 availableModels 限制](figures/agent-skill-model-choose.svg)

### 91.1 Skill 要寫給誰

【整理】依官方的測試問題，**以你會用的最弱模型為準來寫，再用最強的模型檢查有沒有過度說明**：

1. 先決定這份 skill 會在哪些模型上跑（主對話、subagent、`context: fork`）。
2. 在每個模型上用同樣的任務測，看是否做對。
3. 弱模型走偏：補細節或改成低自由度（具體腳本與精確指令）。
4. 強模型被限制：刪掉它本來就知道的說明，改成高自由度。

### 91.2 依任務的脆弱度決定自由度（【官方】逐字，【建議】對應）

| 任務特性 | 自由度 | 寫法 | 對弱模型的風險 |
|---|---|---|---|
| 多條路都行，要看情境判斷 | 高 | 文字說明原則與重點 | 可能抓不到重點，要測 |
| 有偏好的做法，可有變化 | 中 | 偽代碼或帶參數的腳本 | 較穩 |
| 操作脆弱、一步錯全盤錯 | 低 | 具體腳本、精確指令 | 最穩；但腳本要審查（第 22.2 節） |

### 91.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **強模型規劃，便宜模型執行** | `opusplan`；或主對話用強模型，subagent 設 `model: haiku` | 大改動先用 Opus 規劃，再切到 Sonnet 實作 |
| **簡單的 skill 工作交給小模型** | `context: fork` 加 `model`，或 subagent 指定模型 | 格式整理、分類、摘要（摘要說法，需實測） |
| **需要強推理的 skill** | 在 skill 設 `model` 或 `effort` | 複雜的排查流程（欄位說明來自摘要） |
| **用 `availableModels` 限制** | 管理員限制能選的模型，也涵蓋 skill 與 subagent 的覆寫 | 避免有人把所有東西都跑在最貴的模型上 |
| **多人分工（你們的情境）** | 共用的 skill 在各模型上先測；各專案負責人說明「適用的模型」；不要假設別人用同一個模型 | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 91.4 選擇時的取捨（【建議】）

- **先在你會用的模型上測**：官方的三個問題最實用。
- **不要為每個模型各寫一份 skill**：先改成大家都夠用的寫法；真的差異太大再分開（維護成本會加倍）。
- **別把模型寫死在 skill 裡**：別名會隨版本更新；`inherit` 或不設，讓使用者與管理員決定。
- **成本與品質要實測**：官方只說別名的定位（如 `sonnet` 適合範圍明確的較輕任務），沒有 skill 在各模型上的比較數據。

---

## 92. 常見誤解與風險

### 92.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Skill 寫好就到處有效」 | 官方：skill 是模型的外掛，效果取決於底下的模型，要在每個會用的模型上測 |
| 「強模型用的 skill，弱模型也行」 | 官方：對 Opus 剛好的內容，對 Haiku 可能需要更多細節 |
| 「寫得越詳細越好」 | 官方：預設 Claude 已經很聰明，只加它不知道的；強模型可能因過度說明受限 |
| 「skill 的 `model` 欄位會換掉整個 session 的模型」 | 摘要：只管你 `/名稱` 叫用的那個回合；Claude 自己叫用時 session 保持原模型 |
| 「skill 設的 `model` 一定生效」 | 被 `availableModels` 擋下會忽略；來自 MCP 的 skill 也忽略 |
| 「`sonnet` 就是某個固定版本」 | 別名會隨版本更新；各雲端平台的對應也不同 |
| 「subagent 預設用便宜的模型」 | 官方逐字：預設與啟動它的對話同一個模型 |
| 「`--model` 會改成預設」 | 只管那一個 session；`/model` 才會存成新 session 的預設 |
| 「Skill 與 Model 擇一」 | 不同層，要一起調（第 91.3 節） |

### 92.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **換模型後 skill 失效** | 升級或換模型，原本有效的 skill 可能變差 | 換模型前用同樣的任務回歸測試 |
| **只在一個模型上測** | 在 Opus 上有效，Haiku 上走偏 | 在每個會用的模型上測 |
| **指引太細或太粗** | 弱模型缺細節，強模型被綁手綁腳 | 依脆弱度調自由度（第 91.2 節） |
| **成本失控** | 沒有限制時，subagent 沿用主對話的貴模型 | 子任務指定較便宜的模型；管理員限制 |
| **版本與別名漂移** | 別名指向新版，行為變了而你沒察覺 | 重要流程用完整模型 ID 固定；變更後重測 |
| **欄位依賴摘要** | `model`、`effort` 的細節我只讀到摘要 | 以現行官方頁面為準，先小範圍試 |
| **context window 不夠** | 模型的 context 大小不同；skill 本文與壓縮後的保留量有上限 | 精簡；重要的放最前面（第 80.3 節） |

---

## 93. 與前面章節的關係，以及 Model 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **Agent（第 84 到 88 節）** | 迴圈裡決定下一步的就是模型；官方說文中「Claude decides」指的是模型 | 本文第 85.2 節 |
| **Subagent（第 29 到 33 節）** | subagent 可以指定模型；順序是叫用參數、定義、環境變數、主對話 | 本文第 90.3 節 |
| **Settings（第 69 到 73 節）** | `model` 欄位、`availableModels`、環境變數在設定的層級裡 | 本文第 70.2 節 |
| **Prompt（第 79 到 83 節）** | skill 本文進了 context 就影響每個回合；context window 的大小因模型而異 | 本文第 80.3 節 |
| **Tool（第 74 到 78 節）** | 模型決定要不要呼叫工具、傳什麼參數；工具選得準不準也看模型 | 本文第 75.4 節 |
| **模型規格與價格** | 各模型的 context、價格與選型 | 【本庫】[Claude-Model](Claude-Model.md) |
| **偵錯 Context** | 看實際用了哪個模型與送了什麼 | [Context-Debugging](Context-Debugging.md) |

### 93.1 Model 放在哪一層

前面的總表依「何時進 context」或「誰保證」排。**Model 是迴圈的核心**：其餘每一項，都是餵給它的內容或管住它的邊界。【整理】

| 層 | 是什麼 | 詳細說明 |
|---|---|---|
| **Model** | 讀 context、決定下一步的那個大腦 | 本章、[Claude-Model](Claude-Model.md) |
| **餵給它的內容** | Prompt、CLAUDE.md、Rule、Skill、記憶、RAG、工具結果 | 第 79 到 83 節、第 44 到 48 節、第 64 到 68 節、第 18 到 23 節 |
| **它能做的事** | 工具與 MCP | 第 74 到 78 節 |
| **管住它的邊界** | Settings 與 Hook（程式強制） | 第 34 到 38 節、第 69 到 73 節 |
| **把它拆開或編排** | Subagent、Workflow | 第 29 到 33 節、第 54 到 58 節 |

常見的組合（【推論】）：**用最簡單且夠用的模型；skill 在你會用的每個模型上先測；強模型做規劃與難題，便宜的模型做單純的子任務；邊界交給 settings 與 hook。**

---

## 94. Skill 與 Context：一句話差異

![圖：Context 與 Skill 的對照：Context 是模型每個回合看得到的 token 總和，有限，越多越不準（官方稱 context rot），每個回合都付費；Skill 是少放東西進 context 的設計，清單有預算（context 的 1%，每個描述最多 1,536 字元），本文進了就留在對話，每一行都是持續的成本，壓縮後每個只留前 5,000 tokens、合計 25,000；官方結論是找出最小的高訊號 token 集合](figures/agent-skill-context-compare.svg)

前面各組幾乎都提到「何時進 context」。這一組把它當主題：**Context 是模型每個回合看得到的一切，Skill 是少放東西進去的一種設計**。要回答的是：**一個 Skill 在 context 裡佔多少、什麼時候進來、壓縮後剩什麼、怎麼控制。**

| | **Context** | **Skill** |
|---|---|---|
| 一句話 | **工作空間**：模型每個回合看得到的 token 總和 | **按需載入的做法**：描述常駐、本文用到才進來 |
| 有沒有上限 | 有：context window；而且越多越不準 | 清單有預算；壓縮後每個與合計都有上限 |
| 誰放進去 | harness（system prompt、CLAUDE.md、工具定義）、你、工具結果、skill | 你叫用，或模型依描述 |
| 成本 | 每個回合都付費，費用隨大小增加 | 描述每個回合都付；本文進來後也每個回合都付 |
| 壓縮後 | 舊的歷史被摘要 | 描述重建；本文重新附上，有上限，舊的可能被丟 |
| 能不能保證 | 不能保證模型用到哪一段 | 不能保證載入或照做 |

【官方】Anthropic 工程部落格〈Effective context engineering for AI agents〉（2025-09-29，本次完整讀到；非預先核准來源，引文很短）的定義：

> **Context** refers to the set of tokens included when sampling from a large-language model (LLM).

並且「Context, therefore, must be treated as a finite resource with diminishing marginal returns」；模型有「attention budget」；結論是「find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome」。

【整理】三個對照軸：

- **整體與零件**：Context 是全部；Skill 只是往裡面放東西的一種方式。
- **省在哪裡**：Skill 省的是**沒用到的 skill 本文**；用到的 skill 仍然佔空間（第 95.3 節）。
- **不是免費的**：官方逐字：「Every skill in the skill listing adds to your context on every turn.」「Once a skill loads, its content stays in context across turns, so every line is a recurring token cost.」

---

## 95. 各自怎麼運作與逐項比較

### 95.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 95.2 Context 怎麼運作

**啟動時與過程中**（【官方】context window 頁面，本次完整讀到，約 1.2 萬字元，逐字）：

- 啟動時：「Before you type anything: CLAUDE.md, auto memory, MCP tool names, and skill descriptions all load into context.」
- 過程中：「each file read adds to context, path-scoped rules load automatically alongside matching files, and a PostToolUse hook fires after each edit.」
- **看實際佔用**：`/context` 給「a live breakdown by category with optimization suggestions」，包括載入了哪些 CLAUDE.md 與 auto memory 檔。
- 頁面有一個「what loads when」的逐步 token 範例（壓縮前 22,225、壓縮後 17,095 tokens，**是頁面自己的示意數字，不是一般情況**）。

**壓縮後什麼留下**（逐字，表格）：

| 項目 | 壓縮後 |
|---|---|
| 根目錄 CLAUDE.md 與沒有 `paths` 的 rules | 從磁碟重新載入 |
| **Skill 描述** | 依目前的 skills 重建並重新載入（需要 Claude Code v2.1.304 以上） |
| **已叫用的 skill 本文** | 加回，每個 skill 與合計都有 token 上限；最舊的先丟 |
| 有 `paths:` 的 rules | 按需再載入 |
| hook 先前加進的 context | 與其餘對話一起被摘要 |

頁面還說：「Truncation keeps the start of the file, so put the most important instructions near the top of `SKILL.md`.」

**成本面**（【官方】costs 頁面，本次完整讀到，逐字）：

- 「Token costs scale with context size: the more context Claude processes, the more tokens you use.」
- **換任務就 `/clear`**：「Stale context wastes tokens on every subsequent message.」
- **`/compact` 可以加指示**：`/compact Focus on code samples and API usage`；但「compacting a large context is itself a large request」，想重新開始時 `/clear` 不花錢。
- **CLAUDE.md** 在 session 開始時載入；「Skills load on-demand only when invoked, so moving specialized instructions into skills keeps your base context smaller」；CLAUDE.md 盡量在 200 行內。
- **MCP** 工具定義預設延後載入，只有工具名稱與 server 指示進 context；用 `/context` 看佔用。
- **Subagent**：「Delegate these to subagents so the verbose output stays in the subagent's context while only a summary returns to your main conversation.」但 subagent 自己的請求仍計入你的用量。

### 95.3 一個 Skill 在 context 裡的一生

![圖：一個 Skill 在 context 裡的一生：session 開始時名稱與描述進清單，預算約為 context window 的 1%，每個描述最多 1,536 字元，超過先丟最少叫用的；叫用時本文以單一訊息進入對話；之後的回合本文留在 context，不重新讀檔；compact 時描述重建，本文重新附上每個前 5,000 tokens、合計 25,000，最近叫用的優先；clear 換任務重新開始；用 context 與 debug 看實際狀況](figures/agent-skill-context-flow.svg)

【官方】skills 頁面（約 11 萬字元，**本次兩段都逐字讀到完整**，包含前一輪只有摘要的後段），逐字：

**① 描述清單與預算**

- 「The budget scales at 1% of the model's context window.」
- 超出時：「Claude Code drops descriptions starting with the skills you invoke least, so the skills you use most keep their full text.」並在 debug log 寫警告（用 `--debug` 看）。
- **只丟描述，名稱一定還在清單裡**（逐字）：「The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request.」所以被丟的是描述，不是整個 skill。**被丟描述的 skill 還能不能用 `/名稱` 叫用，或由 Claude 靠名稱挑中，官方沒有明說**（【未驗證】）；【推論】你自己 `/名稱` 叫用應該仍可（`disable-model-invocation: true` 的 skill 同樣是描述不在 context、叫用時才載入），Claude 則只剩名稱可以比對。越少叫用越先被丟描述，也就越難被挑中，可能形成惡性循環（【推論】）。
- **每個描述的上限**：`description` 與 `when_to_use` 合計「is truncated at 1,536 characters in the skill listing to reduce context usage」；可用 `skillListingMaxDescChars` 調整。
- **調整預算**：`skillListingBudgetFraction`（如 `0.02` 是 2%）或環境變數 `SLASH_COMMAND_TOOL_CHAR_BUDGET`（固定字元數）；頁面沒有給後者的預設值。
- **`/context`**：「The Skills row in `/context` reports the size of the listing after the budget is applied, so it matches what the model receives.」

**② 控制描述要不要進 context**

- `skillOverrides`：`"on"`（名稱與描述）、`"name-only"`（只有名稱）、`"user-invocable-only"` 與 `"off"`（隱藏）；沒列的視為 `"on"`。
- **從 marketplace 安裝的 plugin 的 skill 不受 `skillOverrides` 影響**，要用 `/plugin` 管理（官方逐字）。要主動讓低優先的 skill 只佔名稱、不佔描述的預算，可以設 `"name-only"`；這比讓系統自己挑哪些描述被丟更可控（【建議】）。
- `disable-model-invocation: true`：「This removes the skill from Claude's context entirely.」，描述不在 context，叫用時才載入完整內容。

**③ 本文的生命週期**

- 叫用後，渲染的 `SKILL.md`「enters the conversation as a single message and stays there across later turns」，Claude Code 不在之後的回合重新讀檔；重複叫用內容相同，只加一則簡短提示。
- **壓縮後**：「re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens.」
- **誰先被丟**：「Claude Code fills this budget starting from the most recently invoked skill, so older skills can be dropped entirely after compaction if you have invoked many in one session.」

**這修正了本庫先前只有摘要的說法**：【本庫】[Claude-Context](Claude-Context.md) 與第 62 節整理過「描述共用約 1% 的 context 預算、每個描述最多 1,536 字元」；這次兩項都在官方 skills 頁面逐字讀到，並補上「超出時先丟最少叫用的」「最近叫用的先填」。

### 95.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | Context | Skill |
|---|---|---|
| 是什麼 | 模型每個回合看得到的 token 總和 | 一份指示，進 context 的方式之一 |
| 上限 | context window（因模型而異，見第 90 節） | 清單預算：context window 的 1%；每個描述 1,536 字元 |
| 常駐成本 | system prompt、CLAUDE.md、工具名稱、skill 描述 | 每個 skill 的名稱與描述（每個回合） |
| 按需成本 | 工具結果、讀進的檔案、對話累加 | 本文（進來後每個回合都付） |
| 壓縮 | 舊歷史被摘要 | 描述重建；本文每個前 5,000、合計 25,000 重新附上 |
| 控制方式 | `/clear`、`/compact`、subagent、精簡 CLAUDE.md | `disable-model-invocation`、`skillOverrides`、預算設定、拆附帶檔 |
| 看實際狀況 | `/context` | `/context` 的 Skills 列（套用預算後的大小）、`--debug` 警告 |
| 失敗方式 | 塞滿、越長越不準、壓縮丟失細節 | 描述被截斷、重要規則被截斷、舊 skill 被丟 |

### 95.5 其他產品的對照

【整理】Codex 等產品的 skill 描述預算與壓縮後的行為，**本次沒有查證**（【未驗證】）。長 context 的注意力問題（重要資訊放開頭與結尾）見 [Long-Context-Note](Long-Context-Note.md)；Claude Code 送出的 context 組成見 [Claude-Context](Claude-Context.md)。

---

## 96. 怎麼選與搭配

![圖：Skill 的 context 成本怎麼控制：描述太多整理合併或 skillOverrides 設成 name-only；只想自己手動用設 disable-model-invocation；描述被截斷縮短或調預算；本文太長拆成附帶檔並把重要的放最前面；換任務用 clear；長對話用 compact 並寫明要保留什麼；大量輸出用 subagent 或 context fork；想看實際佔用用 context 指令](figures/agent-skill-context-choose.svg)

### 96.1 先看實際佔用（【建議】）

1. `/context`：看 Skills 那一列（套用預算後的大小）與整體佔用。
2. `--debug`：清單超出預算時有警告。
3. 看哪些 skill 很少用到：官方說超出時會先丟最少叫用的，這些最先受影響。

### 96.2 控制 Skill 的 context 成本（【建議】對應官方設定）

| 想做的事 | 做法 | 備註 |
|---|---|---|
| 描述太多，佔空間 | 整理合併重疊的 skill；`skillOverrides` 設 `"name-only"` | 描述重疊也會挑錯（第 22 節） |
| 只想自己手動叫用 | `disable-model-invocation: true` | 描述完全不在 context |
| 描述被截斷 | 縮短描述；把「什麼時候用」寫在前面 | 上限 1,536 字元（`description` 加 `when_to_use`） |
| 預算不夠 | 調 `skillListingBudgetFraction` 或 `SLASH_COMMAND_TOOL_CHAR_BUDGET` | 調大會佔更多 context |
| 本文太長 | 拆成附帶檔按需讀取；重要的放 `SKILL.md` 最前面 | 壓縮後只保留開頭 |
| 換任務 | `/clear` | 官方：舊 context 白白佔 token |
| 長對話要壓縮 | `/compact` 並寫明要保留什麼 | 壓縮本身也是一次大請求 |
| 工作會產生大量輸出 | subagent 或 `context: fork` | 只把摘要帶回主對話 |

### 96.3 搭配方式

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **CLAUDE.md 放永遠要遵守的，Skill 放按需的** | 官方：把專門的指示搬到 skill，基礎 context 更小；CLAUDE.md 盡量在 200 行內 | 見第 46 節 |
| **Skill 本文短，附帶檔長** | 本文只放流程與導引，長參考資料放附帶檔 | 見第 19.1 節 |
| **Skill＋Subagent** | 大量探索或輸出交給 subagent | 見第 29 到 33 節 |
| **重要規則放最前面** | 壓縮後截斷保留開頭；長 context 也容易遺失中段 | 見 [Long-Context-Note](Long-Context-Note.md) |
| **多人分工（你們的情境）** | 各專案的 skill 共用同一個清單預算；用 `/context` 看總量，約定描述長度與命名，避免互相擠掉 | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 96.4 選擇時的取捨（【建議】）

- **常駐的越少越好**：每個 skill 的描述每個回合都付；用不到的就隱藏。
- **別把常用的 skill 變成「常駐的長文件」**：本文進了就留著；常用但很長的，改成短本文加附帶檔。
- **叫用很多 skill 的長 session**：舊的 skill 壓縮後可能被整個丟掉，重要的要重新叫用，或換新 session。
- **清單預算是 context 的比例**：模型的 context window 越大，預算越大；換模型（第 90 節）也會改變。

---

## 97. 常見誤解與風險

### 97.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Skill 是免費的，因為按需載入」 | 描述每個回合都付；本文進來後也每個回合都付（官方逐字） |
| 「裝很多 skill 沒關係」 | 清單有預算（context 的 1%）；超出時先丟最少叫用的描述 |
| 「描述可以寫很長」 | `description` 加 `when_to_use` 超過 1,536 字元就截斷 |
| 「叫用過的 skill 會一直完整留著」 | 壓縮後每個只留前 5,000 tokens，合計 25,000；叫用很多時舊的可能被丟 |
| 「壓縮會重新讀 skill 檔案」 | 重新附上的是對話裡最近一次叫用的內容；描述才是從目前的 skills 重建 |
| 「`/context` 顯示的是所有 skill 的全部描述」 | 官方：Skills 列是套用預算後的大小，與模型收到的一致 |
| 「Context 越大越好」 | 官方：有限資源，遞減效益；越多越不準 |
| 「`/compact` 比 `/clear` 好」 | 壓縮本身是一次大請求；要重新開始用 `/clear` 不花錢 |
| 「Skill 與 Context 擇一」 | Skill 是管理 context 的方式之一，與 CLAUDE.md、subagent 搭配 |

### 97.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **描述被預算擠掉** | 裝太多時，最少叫用的先被丟，可能是你以為重要的 | 用 `/context` 與 `--debug` 檢查；整理 skill |
| **描述被截斷** | 「什麼時候用」寫在後面就被截掉 | 把觸發條件放前面 |
| **壓縮後規則消失** | 本文只留前 5,000 tokens；舊 skill 可能整個被丟 | 重要的放最前面；長 session 重新叫用 |
| **本文長期佔空間** | 進來就留著，每個回合付費 | 短本文加附帶檔 |
| **多 skill 互相擠壓** | 多人各自加 skill，共用同一個預算 | 約定描述長度與命名；定期整理 |
| **以為 skill 能無限擴充** | 每個 skill 都有常駐成本 | 一個 skill 只做一件事；合併重疊 |
| **成本失控** | 長對話每個回合都重送整個 context | 換任務 `/clear`；大量輸出交給 subagent |
| **context 越長越不準** | 官方稱 context rot | 保持精簡；重要資訊放開頭 |

---

## 98. 與前面章節的關係，以及 Context 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **CLAUDE.md（第 44 到 48 節）** | 常駐、每次請求都付費；官方建議 200 行內；根目錄的壓縮後重新載入 | 本文第 45.2 節 |
| **Memory（第 49 到 53 節）** | auto memory 與 CLAUDE.md 共用同一個 context 預算 | 本文第 50.2 節 |
| **Prompt（第 79 到 83 節）** | skill 本文以單一訊息進對話，留在之後的回合；壓縮後重新附上 | 本文第 80.3 節 |
| **Model（第 89 到 93 節）** | context window 的大小因模型而異；清單預算是它的 1% | 本文第 90 節 |
| **Tool（第 74 到 78 節）** | 工具定義每次請求都計入；MCP 工具預設延後載入 | 本文第 75.2 節 |
| **Subagent（第 29 到 33 節）** | 獨立 context，只把摘要帶回 | 本文第 30 節 |
| **Agent（第 84 到 88 節）** | context 在回合之間不重設；滿了自動壓縮 | 本文第 85.2 節 |
| **偵錯 Context** | 看實際送出了什麼：`/context`、OTel、proxy | [Context-Debugging](Context-Debugging.md) |
| **Context 的組成** | Claude Code 每次請求送出的 context 分層 | 【本庫】[Claude-Context](Claude-Context.md) |

### 98.1 Context 放在哪一層

前面的總表依「何時進 context」或「誰保證」排。**Context 是它們全部加起來的結果**：前面每一項，都是往裡面放東西或限制它的方式。【整理】

| 層 | 往 context 放什麼 | 詳細說明 |
|---|---|---|
| **啟動時常駐** | system prompt、CLAUDE.md、無條件 rules、auto memory 索引、工具名稱、skill 描述 | 第 44 到 48 節、第 79 到 83 節 |
| **按需進來** | skill 本文、有 `paths` 的 rules、檔案內容、工具結果 | 第 18 到 23 節、第 64 到 68 節 |
| **獨立的 context** | subagent、`context: fork` 的 skill | 第 29 到 33 節 |
| **在 context 外執行** | hook、settings、skill 附的腳本 | 第 34 到 38 節、第 69 到 73 節 |
| **壓縮與清除** | `/compact`、`/clear` | 本章 |

常見的組合（【推論】）：**常駐的越少越好；按需的用附帶檔與短本文；大量輸出交給 subagent；換任務就清；用 `/context` 看實際佔用，而不是猜。**

---

## 99. Skill 與 Instruction：一句話差異

![圖：Instruction 與 Skill 的對照：Instruction 是泛稱，指所有給模型的指示，包括 system prompt、output style、CLAUDE.md、rule、你的 prompt、skill 與 subagent 定義，都進 context，模型讀了再詮釋，都是建議不保證，要保證用 settings 或 hook；Skill 是其中按需的一種，描述常駐、本文用到才進來，可重用、可叫用；官方選擇表：聲音與格式用 output style，專案慣例用 CLAUDE.md，某類任務用 skill，一定要發生用 hook，獨立 helper 用 subagent，啟動時附加用 append-system-prompt](figures/agent-skill-instruction-compare.svg)

「Instruction（指示）」不是一個獨立的機制，而是**一個泛稱：所有寫給模型、要它照著做的文字**。Skill 本身就是一種指示；system prompt、CLAUDE.md、rule、你每次輸入的 prompt 也都是。所以這一組比的不是「兩個東西」，而是：**Skill 在所有的指示裡，是哪一種？該把一條指示寫在哪裡？**

| 指示 | 誰寫 | 什麼時候進 context | 適合放 |
|---|---|---|---|
| **system prompt**（預設加 `--append-system-prompt`） | Claude Code 預設，加你的旗標 | 第一次請求建好，之後重用到壓縮 | 角色、整體工作方式、必須在 system 層級的規定 |
| **output style** | 你或內建 | 啟用後，每次請求都送 | 每個回應的聲音、長度、格式，或不同的角色 |
| **CLAUDE.md** | 你 | 啟動；以 user message 傳在 system prompt 之後 | 專案的慣例、指令、結構 |
| **Rule**（`.claude/rules/`） | 你 | 沒有 `paths:` 的啟動；有的碰到相符檔案時 | 一律要遵守的規定，或只對某些檔案適用 |
| **你的 prompt** | 你，每輪 | 送出的那一輪 | 這一次的需求 |
| **Skill** | 你或團隊 | 描述常駐；本文用到才進來 | 某類任務的流程 |
| **Subagent 定義** | 你 | 啟動該 subagent 時，成為它的 system prompt | 有自己指示、模型與工具的 helper |

【官方】output styles 頁面（本次完整讀到，約 1.7 萬字元，逐字）有一張選擇表（「Choose between an output style and other features」），並說「These features combine」：

| 你想要 | 用 | 官方的理由（逐字） |
|---|---|---|
| 每個回應都是某種聲音、長度或格式，或 Claude 換一個角色 | output style | 「It applies to the whole session, and you switch styles with one command」 |
| Claude 知道你專案的慣例、指令與結構 | CLAUDE.md | 「it stays loaded whichever style you pick」 |
| 某一類任務的指示，如發版清單或審查程序 | **skill** | 「Claude loads it only when you invoke it or the task matches, so it doesn't shape unrelated responses」 |
| 每次都要發生、沒有例外，如每次編輯後格式化或擋下指令 | hook | 「it doesn't depend on Claude following an instruction」 |
| 有自己指示、模型與工具的 helper | subagent | 「It runs in a separate context with its own system prompt and returns a summary」 |
| 啟動 Claude Code 時傳入的一段額外指示 | `--append-system-prompt` | 「It appends to the system prompt without removing anything」 |

【整理】三個對照軸：

- **同一類東西**：它們都是「給模型的指示」，差別只在**誰寫、範圍多大、何時進來、放在哪一層**。
- **Skill 的特點是按需**：官方說它「doesn't shape unrelated responses」，這是它和 output style、CLAUDE.md 最大的不同。
- **都不是保證**：官方逐字：output style「doesn't guarantee that something always happens or never happens」；CLAUDE.md「aren't enforced configuration」。保證要靠 settings 與 hook。

---

## 100. 各自怎麼運作與逐項比較

### 100.1 Skill 怎麼運作

見第 19.1 節：描述常駐、本文被呼叫或描述符合時才載入、附帶檔與腳本按需讀取或在外執行。

### 100.2 其他幾種指示怎麼運作

**system prompt**（第 80.2 節）：預設不公開，第一次請求建好並重用到壓縮；`--append-system-prompt` 附加、`--system-prompt` 取代（取代會丟掉工具指引與安全指示）。

**CLAUDE.md 與 Rule**（第 45.2 節、第 65.2 節）：CLAUDE.md 以 user message 傳在 system prompt 之後；rule 沒有 `paths:` 的啟動就載入，有的碰到相符檔案才載入。

**output style**（【官方】output styles 頁面，完整逐字）：

- 定義：「An output style is a set of instructions that sets Claude's role, tone, and response format」。
- 運作：「An output style changes the instructions Claude Code gives Claude.」「Claude Code sends the active style's instructions with every request.」
- **自訂的 style 預設會拿掉 Claude Code 內建的軟體工程指示**（如怎麼限縮變更、寫註解、驗證工作），除非 frontmatter 設 `keep-coding-instructions: true`（預設 `false`）。
- 範圍：套用到主對話與 fork；「Other subagents run their own system prompt, so styles don't change how they respond.」
- 檔案位置：使用者 `~/.claude/output-styles`、專案 `.claude/output-styles`、managed 政策目錄、plugin 的 `output-styles/`。
- 切換：`/output-style <style>`（無參數則列出）、`/config` 的 Output style、設定檔的 `outputStyle`；中途切換，下一則訊息開始套用。內建有 Default、Proactive、Concise、Explanatory、Learning。

**Subagent 定義**（【官方】sub-agents 頁面，約 11.4 萬字元，**前約 4 萬字元逐字，其餘為摘要**）：

- 逐字：「The body becomes the system prompt that guides the subagent's behavior.」
- 逐字：內建的 Explore 與 Plan「start without your CLAUDE.md files and the git status snapshot to keep research fast and inexpensive」；`omitClaudeMd: true` 可讓 subagent 不帶 CLAUDE.md。
- `skills` 欄位（逐字）：「The full skill content is injected, not only the description.」；沒列出的 skill，subagent 仍可經 `Skill` 工具叫用。
- 摘要：subagent 收到自己的 prompt 加環境資訊、你委派的 prompt、CLAUDE.md（依層級）、git 狀態快照；**看不到主對話的歷史，也看不到你已叫用的 skill**。

### 100.3 各種指示放在哪裡

![圖：各種指示放在哪裡：第一層 system prompt 層，包含預設、append-system-prompt 與 output style；第二層是 CLAUDE.md 等專案指示，以 user message 傳在 system prompt 之後；第三層是對話，包含你的 prompt、skill 本文與工具結果；第四層是 subagent 獨立的一套，定義檔本文是它的 system prompt；第五層是在 context 外由程式執行的 settings 與 hook，可以保證](figures/agent-skill-instruction-flow.svg)

【整理】依官方各頁面歸納，**位置不同，不代表誰比較有權威**：官方沒有說模型怎麼在各層之間權衡，也沒有說 skill 本文的訊息角色（第 80.3 節）。所以「放在 system prompt 就一定優先」是沒有依據的說法。

### 100.4 逐項比較

【整理】依上面與本庫已有內容整理，沒有實測。

| 面向 | system prompt（含 append） | output style | CLAUDE.md／Rule | 你的 prompt | Skill | Subagent 定義 |
|---|---|---|---|---|---|---|
| 誰寫 | Claude Code，加你的旗標 | 你或內建 | 你 | 你，每輪 | 你或團隊 | 你 |
| 範圍 | 整個 session | 整個 session（主對話與 fork） | 專案、個人或組織 | 這一輪 | 任務符合時 | 該 subagent |
| 進 context | 第一次請求，之後重用 | 每次請求都送 | 啟動（或碰到檔案時） | 送出時 | 描述常駐；本文按需 | 啟動 subagent 時 |
| 可重用 | 同 session | 是（一個指令切換） | 是（進 git） | 否 | 是 | 是 |
| 成本 | 每次請求的底層成本 | 每次請求 | 每次請求（無 `paths`） | 每輪輸入 | 描述每回合；本文用到才付 | 獨立 context |
| 能否保證 | 否 | 否（官方逐字） | 否（官方逐字） | 否 | 否 | 否 |
| 失敗方式 | 取代後缺指引 | 自訂的拿掉內建工程指示 | 太長、衝突、過時 | 太長、含糊 | 沒觸發、誤觸發 | 看不到主對話歷史 |

### 100.5 其他產品的對照

【整理】Codex 的常駐指示是 `AGENTS.md`（第 45.4 節、[Claude-Context](Claude-Context.md) §5.3）；Claude Code 兩者都有時預設只讀 CLAUDE.md。**Codex 其他種類的指示（system prompt 自訂、類似 output style 的機制）與其他產品（Cursor 等），本次沒有查證**（【未驗證】）。

---

## 101. 怎麼選與搭配

![圖：指示該寫在哪裡：每個回應要某種語氣長度格式用 output style；專案慣例用 CLAUDE.md；某類任務的指示用 skill；一定要發生用 hook 或 permissions；有自己指示模型工具的 helper 用 subagent；啟動時附加用 append-system-prompt；只對某些檔案適用用 rule 加 paths；這一次的需求用 prompt](figures/agent-skill-instruction-choose.svg)

### 101.1 先問三個問題（【整理】）

1. **這是「一律要這樣」，還是「這件事要這樣做」？** 前者放 CLAUDE.md、rule 或 output style；後者放 skill。
2. **這是這一次的需求，還是會重複？** 一次性寫在 prompt；重複的存成 skill（官方的經驗法則：第三次貼同一份流程）。
3. **一定要發生嗎？** 是：hook 或 permissions，不要只靠任何一種指示。

### 101.2 常見的搭配（【建議】）

| 組合 | 做法 | 例子（示意） |
|---|---|---|
| **CLAUDE.md＋Skill** | CLAUDE.md 放慣例與「什麼情況用哪個 skill」，skill 放流程 | 見第 46 節 |
| **Output style＋CLAUDE.md＋Skill** | style 管說話方式，CLAUDE.md 管專案，skill 管任務；官方說這些會組合 | 教學用的 style 加專案慣例加發版 skill |
| **Skill＋Hook** | skill 寫流程，hook 在事件上強制 | 見第 34 到 38 節 |
| **Subagent＋預載 skill** | subagent 的 `skills` 欄位預載需要的 skill 全文 | 專門的審查 subagent 預載審查 skill |
| **多人分工（你們的情境）** | 公司通用的放組織或 managed 的 CLAUDE.md；各專案的放專案的 CLAUDE.md 與 rules；共用流程做成 skill | 見 [Context-Debugging](Context-Debugging.md) §5.4 |

### 101.3 選擇時的取捨（【建議】）

- **別把同一條指示寫在多個地方**：多處都有，就可能互相矛盾，也沒有仲裁。
- **常駐的越少越好**：system prompt、output style、CLAUDE.md、無條件 rule 都是每次請求付費；流程搬到 skill。
- **只在 system 層級放必要的**：官方 memory 頁面的意思接近「技術上的強制用 settings，行為指引用 CLAUDE.md」（近似轉述）；`--append-system-prompt` 適合啟動時附加，我建議用在非互動與腳本。
- **要保證的，不要只寫成指示**。

---

## 102. 常見誤解與風險

### 102.1 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「Instruction 是一種機制」 | 是泛稱；各種指示的位置、範圍與時機都不同 |
| 「寫在 system prompt 一定優先」 | 官方沒有說模型怎麼權衡各層；CLAUDE.md 是 user message，skill 本文的角色沒說 |
| 「output style 會保證格式」 | 官方逐字：不保證一定發生或一定不發生 |
| 「自訂 output style 只是改語氣」 | 自訂的預設會拿掉內建的軟體工程指示，除非 `keep-coding-instructions: true` |
| 「output style 對所有 subagent 都有效」 | 只套用主對話與 fork；其他 subagent 用自己的 system prompt |
| 「Subagent 會繼承我已叫用的 skill」 | 摘要：看不到；要用 `skills` 欄位預載，或讓它自己叫用 |
| 「Subagent 一定帶 CLAUDE.md」 | 內建的 Explore 與 Plan 不帶；`omitClaudeMd` 也可關掉 |
| 「CLAUDE.md 寫了就會照做」 | 官方逐字：是 context，不是強制設定 |
| 「Skill 與其他指示擇一」 | 層次不同，常搭配（第 101.2 節） |

### 102.2 風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **多處指示互相矛盾** | system prompt、output style、CLAUDE.md、rule、skill 都在 context，沒有仲裁 | 一條規定只寫一處；定期整理 |
| **常駐指示太多** | 每次請求都付費，越長越不準 | 精簡；流程搬到 skill |
| **以為指示等於保證** | 模型可能不照做 | 關鍵邊界用 permissions、sandbox、hook |
| **自訂 style 丟掉工程指引** | 預設不含內建的軟體工程指示 | 需要時設 `keep-coding-instructions: true` |
| **subagent 缺 context** | 看不到主對話歷史、已叫用的 skill；Explore 與 Plan 不帶 CLAUDE.md | 在委派提示裡寫清楚；用 `skills` 預載 |
| **外來指示** | 第三方 skill、外來 repo 的 CLAUDE.md 與 rules、外來 plugin 都是指示的來源，也是注入面（【推論】） | 審查來源；不熟的 repo 先看 `.claude/` |
| **機密放進指示** | 指示每次請求都送出，也常進 git | 不放金鑰與個人資料 |

---

## 103. 與前面章節的關係，以及 Instruction 放在哪裡

| 主題 | 關係 | 來源 |
|---|---|---|
| **CLAUDE.md（第 44 到 48 節）** | 常駐的專案指示；以 user message 傳送 | 本文第 45.2 節 |
| **Rule（第 64 到 68 節）** | 依檔案按需載入的規定 | 本文第 65.2 節 |
| **Prompt（第 79 到 83 節）** | 使用者 prompt 與 system prompt | 本文第 80.2 節 |
| **Subagent（第 29 到 33 節）** | 定義檔的本文是它的 system prompt | 本文第 100.2 節 |
| **Hook、Settings（第 34 到 38 節、第 69 到 73 節）** | 在 context 外由程式執行，可以保證 | 本文第 70.2 節 |
| **Context（第 94 到 98 節）** | 各種指示共用同一個 context；常駐的越少越好 | 本文第 95 節 |
| **偵錯 Context** | 看實際送出的各層指示 | [Context-Debugging](Context-Debugging.md) |

### 103.1 所有的指示，依「誰保證、何時進來」放在一起看

前面的總表各自依不同軸排。【整理】這一張把「給模型的指示」與「由程式保證的設定」放在同一張表：

| 類別 | 項目 | 何時進來 | 能否保證 |
|---|---|---|---|
| **常駐的指示** | system prompt、output style、CLAUDE.md、無條件 rule | 啟動或每次請求 | 否 |
| **按需的指示** | skill 本文、有 `paths:` 的 rule | 叫用或碰到相符檔案時 | 否 |
| **一次性的指示** | 你的 prompt、委派給 subagent 的 prompt | 送出時 | 否 |
| **獨立的一套** | subagent 定義 | 啟動該 subagent 時 | 否 |
| **在 context 外** | settings（permissions、sandbox）、hook | 由程式執行 | **能** |

常見的組合（【推論】）：**常駐的指示越少越好，流程放 skill，一次性的需求放 prompt；一定要發生的交給 settings 與 hook；同一條規定只寫一處。**

---

## 104. 驗證說明與限制

### 104.1 運作模式（第 1 到 10 節）

- 資料日期 2026-12-06。**這份是整理，不是實驗**；我沒有實作或實測任何模式，也沒有跨模式的比較數據。
- **論文結果只來自搜尋結果的摘要**，我沒有開啟論文全文；數字是**該論文當時的模型與基準**（多為 2022 到 2024 年的模型）的報告，不能直接推到現在的模型。
- **Anthropic〈Building effective agents〉**只讀到搜尋結果的摘錄，沒有開啟全文；頁面本身註明部分內容已過時。
- **LangGraph** 的描述來自搜尋結果的摘要，沒有開啟官方文件全文。
- **【未驗證】**：ReAct 的「結束也是一種動作」、Act-only 是 ReAct 論文的對照組之一，是憑記憶寫的。MetaGPT 的搜尋沒有取得結果，所以沒有收錄。
- **API 對應與 Claude 的做法**取自 claude-api 技能文件，模型與參數變動快，請以官方文件為準。
- **「所有模式」沒有做到**：這裡收的是常被命名的模式；沒有涵蓋如 Toolformer 這類訓練導向的方法、各種針對特定領域的 agent 架構，以及之後新出現的名稱。
- 比較表與決策圖是我的歸納（【整理】），**你們的場景可能需要不同的取捨**。

---

### 104.2 記憶規劃（第 11 到 17 節）

- **沒有實測。** 第 14 到第 16 節的流程、決策與對策是設計建議；我沒有建置或測量過任何記憶系統。
- **論文只讀到搜尋摘要。** MemGPT、Generative Agents、CoALA、MINJA 我都沒有開啟論文全文；CoALA 的三類記憶定義來自二手整理，請查原文。數字（98.2%、76.8%、39%、29%）是**搜尋摘要的寫法**，評估條件未核對。
- **官方產品資料沒有開啟完整頁面。** 同一次搜尋裡，memory tool 的頁面有的寫「一般可用」、有的寫「beta，需要標頭」；context editing 與 compaction 的標頭名稱與狀態也請以現行官方文件為準。
- **Claude Code 的記憶行為**來自本庫 [Claude-Context](Claude-Context.md) 的整理（✅ 官方文件，在該文件標明的日期），版本變動快。
- **不涵蓋**：硬體記憶體容量規劃（GPU／RAM、KV cache）；特定向量資料庫或框架的選型；多使用者記憶的隔離實作細節。
- **「記憶」的名詞沒有統一標準。** 這裡的分層與分類是整理用，不是規格。

---

### 104.3 Skill 與 MCP（第 18 到 23 節）

- **沒有實測。** 我沒有建置 MCP server 或自己寫 skill 來驗證；比較表（第 20 節）、選擇圖（第 21 節）與對策（第 22 節）是整理與建議。
- **官方資料只讀到搜尋摘要。** Agent Skills 概覽、Claude Code skills 文件、MCP 規格、OpenAI Codex 文件我都沒有開啟完整頁面；Skills 與 MCP 的並列比較來自概覽頁的搜尋摘要。
- **第三方資料更弱。** OWASP、Snyk、Elastic 的攻擊類型與對策是搜尋摘要；arXiv 2603.22489 只讀到二手摘要，標題與測試條件未核對。
- **規格與功能變動快。** MCP 規格有 2025-11-25、2026-07-28 與草案多個版本，各版本對 session 與狀態的描述不同；Claude Code 的 skill 欄位與 MCP 行為請以現行官方文件為準。本庫 [Claude-Context](Claude-Context.md) 的細節（上限數字、tool search）標 ✅ 的是官方文件在當時的內容。
- **Codex 部分只讀到搜尋摘要**，與 Anthropic 的 `SKILL.md` 格式是否相容未核對。
- **第三方文章提到的 skill 字數與行數上限**沒有在官方頁面確認，不寫入。
- **不涵蓋**：MCP 的授權流程細節（OAuth 等）、server 的開發方法、`mcp-scan` 等掃描工具的實測、Claude API 的 MCP connector 與 Managed Agents 對 skill 的支援。

### 104.4 RAG 與 Skill（第 24 到 28 節）

- **沒有實測。** 我沒有建置 RAG 系統或比較它與 Skill 的效果；比較表（第 25.3 節）、選擇圖（第 26 節）與對策（第 27 節）是整理與建議。
- **RAG 原論文與 PoisonedRAG 只讀到搜尋摘要。** 數字（97%、約 268 萬筆、每題 5 筆）是摘要寫法，測試條件未核對。
- **Contextual retrieval 的 35%、49%、67%** 是 Anthropic 自己的測試，資料集與條件我沒有核對。
- **agentic search 的說法來自第三方文章**（部落格與整理），沒有官方頁面確認；Claude Code 是否仍是這樣做，請以官方文件為準。
- **RAG 的流程細節取自本庫** [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §五（該文件標明哪些是官方、哪些是實務建議），沒有重新核對。
- **取回內容中的指示**這一條是我的類推，沒有找到專門針對 RAG 的間接注入來源。
- **不涵蓋**：向量資料庫與 embedding 模型的選型、RAG 評估方法（如 RAGAS）、GraphRAG 與其他變體、長上下文取代 RAG 的討論（見 [Long-Context-Note](Long-Context-Note.md)）。

### 104.5 Skill 與 Subagent（第 29 到 33 節）

- **沒有實測。** 我沒有建立或比較 subagent 與 skill 的實際效果；比較表（第 30.3 節）、選擇圖（第 31 節）與對策（第 32 節）是整理與建議。
- **Claude Code 的細節取自本庫已整理的文件**：[Claude-Context](Claude-Context.md) §5.6（隔離 context 會有與不會有什麼，✅ 官方文件）、[Claude-Agent](Claude-Agent.md) §1.1、[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §五；我沒有重新核對官方頁面。
- **欄位清單與預設行為**（`tools` 省略時繼承全部、`model` 的 `inherit`、subagent 不能再派 subagent、SDK 的 `agents` 參數）只讀到搜尋摘要，且各頁面之間有舊版與新版的差異（例如 `/agents` 精靈已移除、舊頁面說沒有程式化建立的方式）；**以現行官方文件為準**。
- **Anthropic 多 agent 研究系統的數字**（約 4 倍與 15 倍 token、約 80% 的表現差異來自 token 用量、105.2%）是搜尋摘要，來自 Anthropic 自己的內部評估，條件未核對；其中一部分經由二手整理轉述。
- **「注入被洗白」這一條是我的類推**，沒有找到專門針對 subagent 摘要的來源。
- **Codex 部分**取自本庫 [CodeX-Agent](CodeX-Agent.md)，我沒有為這份文件重新搜尋 OpenAI 的官方頁面。
- **不涵蓋**：Agent teams、Agent View、Workflows 等其他平行工作形態（見 [Claude-Agent](Claude-Agent.md)）；Claude API Managed Agents 的多 agent；subagent 的評估與除錯方法。

### 104.6 Skill 與 Hook（第 34 到 38 節）

- **沒有實測。** 我沒有寫過或測試過 hook；比較表（第 35.3 節）、選擇圖（第 36 節）與對策（第 37 節）是整理與建議。
- **Hook 的細節主要取自本庫** [Claude-Code-CLI](Claude-Code-CLI.md) 十七與 [Claude-Context](Claude-Context.md)（✅ 官方文件在當時的內容）；該文件另標示事件清單中多項「可阻擋」未驗證，我沿用，沒有重新核對。
- **官方 hooks 文件與 Agent SDK hooks 只讀到搜尋摘要。** `agent` 類型 hook 我沒有在搜尋結果中確認；`PostToolUse` 的 exit 2 行為，第三方文章與官方文字有出入，以官方為準。
- **安全面的說法多來自第三方文章**（BeyondTrust、Palo Alto Networks、DEV Community 等的搜尋摘要）；Check Point 的漏洞揭露只有二手報導，**未核對漏洞編號、影響範圍與修補版本**。
- **「模型改用別的工具繞過 matcher」「Stop hook 卡住」「回饋內容被當成指示」「JSON 拼接出錯」這幾條是我的類推**，沒有找到專門的來源。
- **Codex 部分**只取自本庫 [CodeX-CLI](CodeX-CLI.md) 的兩處提及，我沒有搜尋 OpenAI 的官方頁面。
- **不涵蓋**：每個事件的完整輸入輸出 schema、Agent SDK 的各語言 API 細節、hook 與沙箱的交互、企業端的 hook 管理與強制政策。

### 104.7 Skill 與 Plugin（第 39 到 43 節）

- **沒有實測。** 我沒有建立或安裝過 plugin；比較表（第 40.3 節）、選擇圖（第 41 節）與對策（第 42 節）是整理與建議。
- **Plugin 的結構、命名空間、manifest、發佈與強制啟用主要取自本庫**：[Claude-Plugin-Internal](Claude-Plugin-Internal.md)（✅ 官方文件在該文件標明的 2026-11-11）、[Claude-Context](Claude-Context.md) §六、[Claude-Code-Skills](Claude-Code-Skills.md)；我沒有重新核對官方頁面。
- **官方 plugins 概覽頁與 plugin 安全說明只讀到搜尋摘要**，沒有開啟完整頁面；「marketplace 是目錄不是代管商店」「`/plugin` 詳情不顯示 hook 指令」「hook 與 MCP 在沙箱外執行」都是摘要的寫法，以現行官方文件為準。
- **第三方資料更弱。** PromptArmor 的 marketplace 假冒研究只讀到搜尋摘要；Red Hat 的文章是二手轉述，**我沒有核對 PromptArmor 原文**，攻擊鏈細節與修補狀況未核對。另有部落格說「skill 通用、plugin 只限 Claude Code」，官方頁面沒有這樣表述，我沒有採用。
- **「自動更新帶進新內容」「注入經打包被擴大」這類說法是我的類推**；「plugin 本身不另佔 context」在本庫也標為推論。
- **Codex 部分**只取自本庫 [CodeX-CLI](CodeX-CLI.md)，我沒有搜尋 OpenAI 的官方頁面；Codex plugin 可以放哪些元件**未核對**。
- **不涵蓋**：marketplace 的建立與維護細節、`claude plugin eval` 與 `validate` 的使用、LSP、output style 等其他元件、企業端的 plugin 管理政策細節（見本庫 Claude-Plugin-Internal §十一）。

### 104.8 Skill 與 CLAUDE.md（第 44 到 48 節）

- **沒有實測。** 我沒有量測 CLAUDE.md 長度對遵守程度的影響，也沒有比較把規則放在 CLAUDE.md 與 skill 的實際效果；比較表（第 45.3 節）、選擇圖（第 46 節）與對策（第 47 節）是整理與建議。
- **載入時機、位置、`paths:`、壓縮後行為、AGENTS.md 的規則主要取自本庫** [Claude-Context](Claude-Context.md)（✅ 官方文件在該文件標明的日期）與 [Claude-Code-Skills](Claude-Code-Skills.md)；我沒有重新核對官方頁面，版本與預設值（例如 AGENTS.md 的預設行為需要的 Claude Code 版本）請以現行官方文件為準。
- **官方 memory 頁面只讀到搜尋摘要**，沒有開啟完整頁面；「當作 context，不是強制設定」「用 `/context` 確認載入」是摘要的寫法。「200 行內」的建議取自本庫對官方的整理，**不是**我重新讀到的官方原文。
- **第三方資料只讀到搜尋摘要，且互有出入。** 「太長會被較不可靠地遵守」「多少行最好」「SKILL.md 的行數上限」都來自部落格，數字各家不同、條件未核對，我沒有把任何行數當成規格寫入。
- **「外來 repo 的 CLAUDE.md 是注入面」「機密不要放 CLAUDE.md」是我的類推**，沒有找到專門針對 CLAUDE.md 的來源。
- **Codex 部分**只取自第 20.1 節（搜尋摘要）與本庫 Claude-Context §5.3；Codex 的階層、載入順序與大小限制**未核對**。
- **不涵蓋**：auto memory 的細節（見第 11 到 17 節）、`claudeMdExcludes` 與組織管理的 CLAUDE.md 的部署、output style、CLAUDE.md 的寫作範本與自動產生（`/init`）。

### 104.9 Skill 與 Memory（第 49 到 53 節）

- **沒有實測。** 我沒有比較 skill 與記憶在實際使用中的效果，也沒有試過「記憶畢業成 skill」的流程；比較表（第 50.3 節）、選擇圖（第 51 節）與對策（第 52 節）是整理與建議。
- **auto memory 的位置、載入、開關、與 CLAUDE.md 的關係、壓縮後與 subagent 的行為主要取自本庫** [Claude-Context](Claude-Context.md)（✅ 官方文件在該文件標明的日期）；我沒有重新核對官方頁面，版本與預設值請以現行官方文件為準。
- **API memory tool 與官方 memory 頁面只讀到搜尋摘要**，沒有開啟完整頁面；操作清單（是否有 rename）、各指令參數、正式推出或 beta 的狀態，各頁面之間**有出入**，我沒有解決。
- **我沒有找到官方對「什麼放 memory、什麼放 skill」的選擇規則**；第 51.1 節的三個問題與第 51.2 節的流程是我的設計建議，不是官方做法。
- **第三方資料只讀到搜尋摘要**，多為部落格與鏡像頁，彼此說法不完全一致，我只用在標明的地方。
- **「記憶可能記下機密」「記憶與 skill 互相矛盾」「skill 不會自己學」是我的類推**，沒有找到專門來源。
- **記憶注入的數字（MINJA 等）沿用第 16 節**，條件未核對，這裡不重複展開。
- **Codex 部分沒有做**：本庫沒有整理 Codex 的記憶機制，我也沒有搜尋 OpenAI 的官方頁面。
- **不涵蓋**：Claude API 的 context editing 與 compaction 細節（見第 14.5 節）、向量庫與 Wiki 式記憶（見第 13 節與第 24 到 28 節）、多使用者記憶隔離的實作、記憶的自動評估。

---

### 104.10 Skill 與 Workflow（第 54 到 58 節）

- **沒有實測。** 我沒有執行過任何 workflow，也沒有比較 skill 與 workflow 在實際任務中的結果、成本或穩定度；比較表（第 55.4 節）、選擇圖（第 56 節）與對策（第 57 節）是整理與建議。
- **Claude Code workflows 頁面本次有開啟**，但是透過抓取工具回傳的**摘要**，不是我逐字核對全文；定義、啟動方式、確認提示、並行與總量上限、`/workflows` 操作、儲存位置、失敗恢復與可用性的說法取自該摘要，版本號與預設值請以現行官方頁面為準。
- **狀態不明**：官方頁面本身沒有標 beta 或正式；搜尋摘要互相不一致（官方部落格稱正式推出、第三方文章稱研究預覽、更新日誌標 beta）；我沒有解決，標為【未驗證】。
- **worktree 隔離不明**：本庫兩處整理不一致（Claude-Agent §1.4 一處寫各 agent 可選 worktree、一處寫檔案隔離為無），官方 workflows 頁面沒有把它當作功能說明；第 57 節要求不要假設有隔離。
- **hook 是否對 workflow 內的 agent 觸發，我沒有查到**，第 56.3 節標為【未驗證】。
- **「Skill 與 Workflow 搭配」（每個 agent 照同一份 skill 做事）是我的設計建議**，沒有查到官方做法，也沒有實測；是否能對 workflow 內的 agent 預載 skill，我沒有確認。
- **「什麼時候該升級成 workflow」（第 56.2 節）是我的判斷準則**，不是官方規則。
- **成本數字**：workflows 頁面的「Large workflow」門檻（超過 25 個 agent 或預估超過 150 萬 token）取自上述摘要；第 31.2 節的約 4 與 15 倍來自 Anthropic 的另一份描述，條件未核對；兩者不能直接比較。
- **Codex 部分只引用本庫**（[CodeX-Agent](CodeX-Agent.md)：無內建對應）；我沒有搜尋 OpenAI 的官方頁面。
- **通用 workflow（Anthropic 五種模式、圖與狀態機、n8n、LangGraph）只簡述**，沿用第 8 節與 [AI-Agent-Frameworks](AI-Agent-Frameworks.md) 的內容與限制，沒有重新核對。
- **第三方資料只讀到搜尋摘要**（標題與摘錄），沒有開啟全文。
- **不涵蓋**：workflow 腳本的撰寫語法與 API、`/workflow-authoring` 的使用細節、`/batch` 與 agent teams 的逐項比較（見 Claude-Agent）、各雲端平台上的差異。

---

### 104.11 Skill 與 Command（第 59 到 63 節）

- **沒有實測。** 我沒有建立或搬移過任何 command 或 skill，也沒有試過 shell 注入、串接或同名優先序；比較表（第 60.4 節）、選擇圖（第 61 節）、搬家步驟（第 61.2 節）與對策（第 62 節）是整理與建議。
- **官方頁面有開啟，但不全是逐字**：
  - skills 頁面（與內容相同的 slash-commands 頁面）約 11 萬字元，只有前約 4 萬字元逐字，其餘（frontmatter 表、參數表、叫用表、context 預算）只讀到抓取工具的摘要。
  - commands 頁面共約 6 萬字元，只讀到前約 4 萬字元，其餘為摘要。
  - plugins-reference 完整讀到。
- **「併入 skill」「較舊的格式，仍有效」「新做請用 skill」「command 與 skill 的 frontmatter 相同，除了 `name` 與 `paths`」是逐字取自官方頁面**；官方沒有說 `commands/` 棄用。第三方文章說某版本（v2.1.88）棄用，與官方頁面不符，我沒有解決，標為【未驗證】。
- **沒有核對的**：個人層級的 commands 位置；單檔 `commands/*.md` 在 plugin 裡的命名空間（頁面只在 `commands` 物件對映的寫法舉例）；MCP 提示成為指令的命名格式；參數替換與 shell 注入對單檔 command 是否逐項相同（我是依「frontmatter 相同」類推）。
- **搬家步驟（第 61.2 節）是我的整理**；官方只說「要加腳本就轉成 skill」。
- **Codex 部分沒有開啟任何官方頁面**（`developers.openai.com` 連不上）：custom prompts 棄用、路徑與 `/prompts:` 的說法來自搜尋摘要；v0.117.0 是否移除舊指令，各來源說法不一致；skills 的 repo 層級路徑有出入；【本庫】沒有整理 custom prompts。
- **第三方資料只讀到搜尋摘要**，多為部落格；我只用在標明的地方。
- **「skill 取代內建指令只是遮蔽」「MCP 提示內容不受你控制」是我的類推**。
- **不涵蓋**：每個 frontmatter 欄位的完整語法、claude.ai 與 Skills API 的上傳規格、Agent SDK 中的自訂指令、各雲端平台上的差異。

---

### 104.12 Skill 與 Rule（第 64 到 68 節）

- **沒有實測。** 我沒有建立過 `.claude/rules/` 的檔案，也沒有試過 `paths:` 的比對、YAML 壞掉時的行為、symlink 或壓縮後的載入；比較表（第 65.3 節）、選擇圖（第 66 節）、對策（第 67 節）是整理與建議。
- **官方 memory 頁面本次有開啟，但不是全文**：頁面約 5.5 萬字元，只有前約 4 萬字元（約 72%）逐字，其餘為抓取工具的摘要；skills 頁面約 11 萬字元，只有前約 4 萬字元（約 36%）逐字。**逐字的部分**：rules 的位置與遞迴發現、symlink、`paths:` 的寫法與「只讀 `paths` 欄位」、YAML 失敗時視為沒有 `paths`、載入時機（Read、Write、Edit 與讀單一檔案的 Bash）、個人與專案規則的先後與衝突、沒有 `paths` 的規則與 `.claude/CLAUDE.md` 同樣的優先序、`claudeMdExcludes`，以及兩段 rules 與 skill 分工的引文。**只讀到摘要的部分**：壓縮後的行為、單檔 40,000 字元的上限、`InstructionsLoaded` hook、Skill 的 `paths` 欄位說明；這些請以現行官方頁面為準。
- **沒有查到或沒有確認的**：rule 檔是否支援 `@` 匯入；規則是否出現在 `/memory` 與 `/context` 的清單（頁面逐字只提到用 `/context all` 看 CLAUDE.md 的 Memory files）；沒有 `paths` 的規則與 CLAUDE.md 之間的先後；「只列出檔案」是否會觸發有 `paths:` 的規則；Skill 的 `paths` 載入時機；plugin 能否附帶 rules。這幾項在本章都標為【未驗證】或【推論】。
- **壓縮後的說法有兩個來源**：頁面摘要說有 `paths:` 的規則「按需再載入」，本庫 Claude-Context 的整理是會被摘要掉、用到時再載入；我把兩者合併成「壓縮後不在 context，要重新碰到相符檔案」，這是整理，不是官方原文。
- **Cursor 的 rules 與 Codex 的對應機制我沒有查證**，第 65.4 節只標示名稱；Codex 的 `AGENTS.md` 只引用本庫第 45.4 節。
- **「規定與流程」的分法、第 66 節的拆分步驟與多人分工做法是我的設計建議**，沒有實測，官方沒有這樣寫。
- **不涵蓋**：各層 CLAUDE.md 的完整載入細節（見第 44 到 48 節）、管理員層級設定的發佈方式、各雲端平台上的差異。

---

### 104.13 Skill 與 Settings（第 69 到 73 節）

- **沒有實測。** 我沒有建立或修改過任何 `settings.json`，也沒有試過層級覆寫、清單合併、deny 的優先、信任提示或 managed 設定；比較表（第 70.3 節）、選擇圖（第 71 節）、對策（第 72 節）是整理與建議。
- **官方頁面有開啟，但不全是逐字**：
  - settings 頁面（約 4.6 萬字元）完整逐字讀到：檔案位置、層級與優先序、清單合併、環境變數、嚴格 JSON、`$schema`、`/config`、`/status`、`--settings`。
  - permissions 頁面（約 9.7 萬字元）前約 8 萬字元（約 82%）逐字，其餘為摘要：評估順序（deny、ask、allow）、「由 Claude Code 執行，不是模型」、阻擋型 hook 高於 allow、`defaultMode` 的限制、語法例子是逐字；「任何一層的 deny，其他層都不能推翻」與「各層規則合併」來自摘要。
  - settings-reference 頁面約 49 萬字元，**只讀到前約 4 萬字元的索引表**；`skillOverrides`、`strictKnownMarketplaces` 的索引列為摘要，其餘各鍵（hooks、env、claudeMdExcludes、sandbox 等）的細節都沒有讀到，本章只引用索引列的一句話。
- **沒有查到或沒有確認的**：managed 設定在各作業系統的路徑；`Skill(name)` 與 `Skill(name *)` 這類 skill 權限規則的寫法（頁面只逐字寫到 `Skill(skill:<name>)` 的 deny）；`--setting-sources` 的可用值；settings 檔內容是否送給模型（官方沒有寫，我只能說「它的作用是被程式執行」）。
- **「Skill 與 Settings 的分工」（第 71.1 節的兩個問題）、第 71.3 節的搭配與第 72.2 節的對策是我的設計建議**，官方沒有這樣寫。
- **Codex 部分只引用本庫與一則 GitHub 原文**：`developers.openai.com` 連不上（ENOTFOUND），GitHub 的 `docs/config.md` 只有指向官方頁面的連結，唯一取得的原文是 `requirements.toml` 的 `allow_managed_hooks_only`；Codex 的優先序、專案層設定檔位置、skill 啟用鍵、受管設定格式我都沒有查證，標為【未驗證】。
- **不涵蓋**：settings 的完整鍵清單、權限規則的完整語法（Bash、PowerShell、MCP 的比對細節）、sandbox 的設定、managed 設定的發佈方式、各雲端平台上的差異。

---

### 104.14 Skill 與 Tool（第 74 到 78 節）

- **沒有實測。** 我沒有定義過工具、寫過 MCP server，也沒有觀察過 `Skill` 工具的實際請求與回應；比較表（第 75.4 節）、選擇圖（第 76 節）、對策（第 77 節）是整理與建議。
- **官方頁面有開啟，但不全是逐字**：
  - tool use 概覽（platform.claude.com，約 3.5 萬字元）完整讀到：工具定義、`tool_use` 與 `tool_result`、client 與 server tools、計入 input tokens。
  - tools-reference（約 9.8 萬字元）前約 4 萬字元逐字，其餘為摘要：工具名稱表、`ToolName(specifier)` 規則格式、`Skill(deploy *)` 例、subagent 的工具解析是逐字；「需要權限的完整清單」與 MCP 載入細節沒有讀到。
  - skills 頁面（約 11 萬字元）前約 4 萬字元逐字：`allowed-tools` 的語意（預先放行、不限制）、`disallowed-tools`、`disable-model-invocation` 與「MCP skill 忽略這些欄位」中，只有最後一項是逐字，其餘為摘要。
- **本章修正了第 104.13 節的一句話**：該節（原第 74.13 節）寫「沒有在頁面上看到 `Skill(name *)`」，是因為當時讀的是 settings 與 permissions 頁面；tools-reference 的規則表有 `Skill(deploy *)` 的例子。第 104.13 節的原文我沒有改動。
- **沒有查到或沒有確認的**：`mcp__<server>__<tool>` 的命名；MCP 工具定義載入 context 的完整行為（只有 `ToolSearch` 與 `WaitForMcpServers` 的表格列，以及本庫 Claude-Code-CLI 的 Tool Search 整理）；哪些內建工具預設需要權限的完整清單；`Skill` 工具的實際請求格式與載入機制（頁面只說經過既有的 `Skill` 工具）。
- **「skill 的腳本經 `Bash` 執行、受同樣權限規則」是我的推論**；官方頁面沒有這樣逐字寫。
- **第 76 節的分界與取捨表是我的設計建議**，官方沒有這樣寫。
- **其他產品（Codex 等）沒有查證**，第 75.5 節只標示。
- **不涵蓋**：自訂工具的寫法與 SDK、各個內建工具的完整參數、server tools 的計價、`tool_choice` 與平行工具呼叫、各雲端平台上的差異。

---

### 104.15 Skill 與 Prompt（第 79 到 83 節）

- **沒有實測。** 我沒有用過 `--system-prompt` 或 `--append-system-prompt` 觀察實際效果，也沒有看過 skill 本文進對話時的訊息格式；比較表（第 80.4 節）、選擇圖（第 81 節）、對策（第 82 節）是整理與建議。
- **官方頁面有開啟，但不全是逐字**：
  - cli-reference 與 memory 頁面完整逐字讀到：四個 system prompt 旗標、取代與附加的後果、預設只建一次、快取斷點、CLAUDE.md 以 user message 傳在 system prompt 之後。
  - skills 頁面約 11 萬字元，前約 8 萬字元逐字：單一訊息、留在之後的回合、重複叫用、壓縮後重新附上（5,000 與 25,000 tokens）、`$ARGUMENTS`；後段的疑難排解只讀到摘要。
  - Prompting best practices（platform.claude.com，約 8.4 萬字元）前約 4 萬字元逐字，其餘為摘要；該頁沒有 system prompt 的專頁。
  - 「Claude Code's system prompt isn't published」取自前一輪讀 permissions 頁面時取得的逐字內容，本次沒有重新開啟。
- **沒有查到或沒有確認的**：skill 本文進對話時的訊息角色；用 `--system-prompt` 取代時 CLAUDE.md 是否仍載入；頁面說「五個旗標」但本章只列了逐字讀到的四個；API 的 `system` 與使用者輪次內容的差別；system prompt 快取的細節。
- **「使用者 prompt 的角色是 user」「system prompt 是 system 角色」是通識與頁面用語的整理**，不是這幾頁逐字寫的完整說明。
- **第 81 節的分界與把 prompt 變成 skill 的步驟是我的設計建議**，官方沒有這樣寫。
- **提示詞工程技巧（few-shot、角色、格式等）不在本章範圍**，只引用 Prompting best practices 的一句話；Codex 等其他產品沒有查證。
- **不涵蓋**：API 層 system 參數的完整行為、prompt caching 的計價、各雲端平台上的差異。

---

### 104.16 Skill 與 Agent（第 84 到 88 節）

- **沒有實測。** 我沒有寫過或跑過 Agent SDK 的迴圈，也沒有觀察過 skill 載入時的實際訊息；比較表（第 85.4 節）、選擇圖（第 86 節）、對策（第 87 節）是整理與建議。
- **官方頁面都完整讀到**（沒有截斷）：
  - Claude Code 的 how Claude Code works 頁面（約 2 萬字元）與 Agent SDK 的 agent-loop 頁面（約 4.1 萬字元）、skills 頁面（約 2.9 萬字元）；後兩者的網址由 platform.claude.com 轉到 code.claude.com。
  - Anthropic 工程部落格〈Building effective agents〉（2024-12-19，約 2.3 萬字元；頁面註明工具環境自當時已有變化）與〈Equipping agents for the real world with Agent Skills〉（2025-10-16，約 1.3 萬字元）。
  - 這兩篇部落格是非 Claude Code 文件的通則性文章，不代表 Claude Code 的實作細節。
- **有一處說法我不斷言**：Agent Skills 文章說 skill 的 `name` 與 `description` 預先載入「its system prompt」；第 80.2 節整理的 Claude Code 文件沒有說 skill 描述放在哪一層（CLAUDE.md 逐字是 user message）。兩者可能只是通則與實作的差別，我沒有查證。
- **「agent 不需要 skill 也能跑」「skill 不是小 agent」是我的整理**：依據是官方把 agent 定義為「LLMs using tools based on environmental feedback in a loop」，而 skill 是 `SKILL.md` 目錄；官方沒有逐字寫這兩句。
- **第 86 節的選擇順序與「一個 agent 掛很多 skill 或很多專門 agent」的取捨表是我的設計建議**，官方沒有這樣寫。
- **沒有查證**：Codex、LangGraph、n8n 等其他產品與框架怎麼對應 skill（第 85.5 節只標示）。
- **不涵蓋**：Agent SDK 的完整 API 與選項、多 agent 協作的架構細節（見 [Claude-Agent](Claude-Agent.md)）、各種 agent 評估方法、各雲端平台上的差異。

---

### 104.17 Skill 與 Model（第 89 到 93 節）

- **沒有實測。** 我沒有在不同模型上比較過同一份 skill，也沒有設定過 skill 的 `model` 或 `effort`；比較表（第 90.4 節）、選擇圖（第 91 節）、對策（第 92 節）是整理與建議。
- **官方頁面有開啟，但不全是逐字**：
  - skill 撰寫最佳實務（platform.claude.com，約 4.7 萬字元）完整逐字讀到：測試問題、簡潔、自由度、500 行、描述。
  - model-config 頁面約 14.5 萬字元，前約 4 萬字元逐字：別名表、設定模型的優先序、`availableModels`、`/model` 行為；**effort 等級的優先序與預設值、`ANTHROPIC_DEFAULT_*_MODEL`、`CLAUDE_CODE_SUBAGENT_MODEL` 的細節是摘要**；最後約 4.7 千字元沒有讀到。
  - sub-agents 頁面約 11.4 萬字元，前約 4 萬字元逐字：`model` 欄位值、模型順序、內建 agent 的模型、固定單一模型。
  - skills 頁面約 11 萬字元：**`model` 與 `effort` 欄位的說明、`context: fork`、MCP skill 忽略這些欄位，只讀到摘要**，不是逐字。
- **沒有查到或沒有確認的**：skill 的 `model` 是否只影響「該回合」（摘要寫「for the turn」，沒有逐字說明）；`model` 欄位完整可用的值；effort 各等級在各模型上的實際差異；skill 在各模型上的實測差異。
- **別名對應（opus、sonnet、haiku 目前各對應 5.5）是該頁面當時的內容**，會隨版本改變；Bedrock 等雲端平台不同。模型規格與價格我沒有重新查證，只引用 Claude-Model（資料快取 2026-10-06）。
- **第 91 節的「以最弱模型為準來寫」「不要為每個模型各寫一份」與搭配表是我的設計建議**，官方沒有這樣寫；官方只說要在每個會用的模型上測。
- **沒有查證**：Codex 等其他產品的模型選擇與 skill 對應（第 90.5 節只標示）。
- **不涵蓋**：各模型的規格、價格、推理機制與 API 差異（見 Claude-Model）、模型評估方法、各雲端平台上的差異。

---

### 104.18 Skill 與 Context（第 94 到 98 節）

- **沒有實測。** 我沒有量測過實際的 skill 描述與本文佔多少 token，也沒有觀察過壓縮後哪些 skill 被丟掉；比較表（第 95.4 節）、控制表（第 96.2 節）、對策（第 97 節）是整理與建議。
- **官方頁面都完整讀到**：
  - context window 頁面（約 1.2 萬字元）、costs 頁面（約 4.7 萬字元）完整逐字。
  - skills 頁面（約 11 萬字元）以兩段逐字讀完（前一輪只有後段摘要，本次補齊）：清單預算 1%、每個描述 1,536 字元、`skillListingBudgetFraction`、`SLASH_COMMAND_TOOL_CHAR_BUDGET`、`skillListingMaxDescChars`、`skillOverrides`、`disable-model-invocation`、本文生命週期、5,000 與 25,000 的上限。
  - Anthropic 部落格〈Effective context engineering for AI agents〉（2025-09-29，約 2.4 萬字元）完整讀到；非預先核准來源，只用很短的引文；通則性文章，不代表 Claude Code 的實作細節。
- **沒有查到的**：`SLASH_COMMAND_TOOL_CHAR_BUDGET` 的預設值；每個 skill 描述或本文實際多少 token（context window 頁面只有示意數字）；Skill 描述重建「需要 v2.1.304 以上」之前的行為；CLAUDE.md 大小的數字上限（只有「200 行內」的建議）。
- **context window 頁面的 token 數（22,225 與 17,095 等）是頁面自己的示意範例**，我只在第 95.2 節提到，沒有當成一般情況。
- **「省在沒用到的 skill、用到的仍佔空間」「別把常用的 skill 變成常駐的長文件」是我的整理與建議**；官方逐字的是「every line is a recurring token cost」。
- **清單預算是 context window 的 1%，所以換模型會改變預算**是我依官方逐字（「scales at 1% of the model's context window」）做的推論。
- **沒有查證**：Codex 等其他產品的描述預算與壓縮行為（第 95.5 節只標示）。
- **不涵蓋**：context window 的底層（KV cache、注意力機制，見 [Transformer-Attention](Transformer-Attention.md)）、prompt caching 的計價、RAG 與長 context 的取捨（見 [Enterprise-AI-Integration](Enterprise-AI-Integration.md)）、各雲端平台上的差異。

---

### 104.19 Skill 與 Instruction（第 99 到 103 節）

- **沒有實測。** 我沒有定義過 output style，也沒有比較過各種指示放在不同位置的實際效果；比較表（第 100.4 節）、選擇表（第 101 節）、對策（第 102 節）是整理與建議。
- **這一組的主軸是官方 output styles 頁面的選擇表**：該頁完整逐字讀到（約 1.7 萬字元）；表中的六列與「These features combine」都是逐字。
- **官方頁面有開啟，但不全是逐字**：
  - memory 頁面約 5.5 萬字元，前約 4 萬字元逐字（「context, not enforced configuration」「CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer」等）；與 system prompt、hook、`--append-system-prompt`、`includeGitInstructions` 的比較只讀到摘要。
  - sub-agents 頁面約 11.4 萬字元，前約 4 萬字元逐字：「The body becomes the system prompt」、Explore 與 Plan 不帶 CLAUDE.md、`omitClaudeMd`、`skills` 欄位注入全文；**subagent 收到哪些內容的完整清單，以及看不到主對話歷史與已叫用的 skill，是摘要**。
- **沒有查到的**：subagent 是否繼承父層的 skill（頁面沒有明說）；output style 與 `--append-system-prompt` 同時用時的順序；官方沒有說明模型怎麼在各層指示之間權衡。
- **「Instruction 是泛稱」「位置不同不代表誰比較有權威」是我的整理**：依據是官方沒有說明各層的權衡與 skill 本文的訊息角色；官方沒有使用「Instruction」當作一個分類名稱，只在各處以 instructions 描述各種機制（如 output style 的定義）。
- **第 101 節的三個問題與搭配表是我的設計建議**，官方只有選擇表。
- **沒有查證**：Codex 其他種類的指示與 Cursor 等產品（第 100.5 節只標示）。
- **不涵蓋**：提示詞撰寫技巧（few-shot、角色、格式等）、output style 的寫法細節、各雲端平台上的差異。

---

## 105. 參考

### 105.1 運作模式

論文與原文（**搜尋結果摘要，我沒有開啟全文**）：

- ReAct：Yao 等，*ReAct: Synergizing Reasoning and Acting in Language Models*（2022）：<https://arxiv.org/abs/2210.03629>
- 思維鏈：Wei 等，*Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*（2022）：<https://arxiv.org/abs/2201.11903>
- 自我一致性：Wang 等，*Self-Consistency Improves Chain of Thought Reasoning in Language Models*（2022）：<https://arxiv.org/abs/2203.11171>
- Plan-and-Solve：Wang 等，*Plan-and-Solve Prompting*（2023）：<https://arxiv.org/abs/2305.04091>
- ReWOO：Xu 等，*ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models*（2023）：<https://arxiv.org/abs/2305.18323>
- LLMCompiler：Kim 等，*An LLM Compiler for Parallel Function Calling*（2023）：<https://arxiv.org/abs/2312.04511>
- Self-Refine：Madaan 等，*Self-Refine: Iterative Refinement with Self-Feedback*（2023）：<https://arxiv.org/abs/2303.17651>
- Reflexion：Shinn 等，*Reflexion: Language Agents with Verbal Reinforcement Learning*（2023）：<https://arxiv.org/abs/2303.11366>
- Tree of Thoughts：Yao 等，*Tree of Thoughts: Deliberate Problem Solving with Large Language Models*（2023）：<https://arxiv.org/abs/2305.10601>
- LATS：Zhou 等，*Language Agent Tree Search Unifies Reasoning, Acting, and Planning in Language Models*（2023）：<https://arxiv.org/abs/2310.04406>
- CodeAct：Wang 等，*Executable Code Actions Elicit Better LLM Agents*（2024）：<https://arxiv.org/abs/2402.01030>
- AutoGen：Wu 等，*AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation*（2023）：<https://arxiv.org/abs/2308.08155>

官方與文件（**搜尋結果摘錄，沒有開啟全文**）：

- Anthropic，*Building effective agents*：<https://www.anthropic.com/engineering/building-effective-agents>
- LangGraph Graph API：<https://docs.langchain.com/oss/python/langgraph/graph-api>

本庫：[Agentic-Engineering](Agentic-Engineering.md)（Context、Harness、Loop、Graph）、[Claude-Agent](Claude-Agent.md)（平行工作方式與多 agent）、[CodeX-Agent](CodeX-Agent.md)、[Enterprise-AI-Integration](Enterprise-AI-Integration.md)（六個整合層次、權限階梯）、[Claude-Context](Claude-Context.md)、[Claude-Coredump-Agent](Claude-Coredump-Agent.md)、[Claude-Coredump-Code](Claude-Coredump-Code.md)。

### 105.2 記憶規劃

**【論文】（只讀到搜尋摘要）**

- MemGPT: Towards LLMs as Operating Systems（Packer 等）：[arXiv 2310.08560](https://arxiv.org/abs/2310.08560)
- Generative Agents: Interactive Simulacra of Human Behavior（Park 等，2023）：[arXiv 2304.03442](https://arxiv.org/abs/2304.03442)
- Cognitive Architectures for Language Agents（CoALA；Sumers 等）：[arXiv 2309.02427](https://arxiv.org/abs/2309.02427)
- Memory Injection Attacks on LLM Agents via Query-Only Interaction（MINJA；Dong 等）：[arXiv 2503.03704](https://arxiv.org/abs/2503.03704)
- Memory Poisoning Attack and Defense on Memory Based LLM-Agents：[arXiv 2601.05504](https://arxiv.org/abs/2601.05504)
- Reflexion（Shinn 等，2023）：[arXiv 2303.11366](https://arxiv.org/abs/2303.11366)

**【官方】（只讀到搜尋摘要）**

- [Memory tool（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
- [Context editing（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-editing)
- [Compaction（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/compaction)
- [Managing context on the Claude Developer Platform（Anthropic）](https://www.anthropic.com/news/context-management)
- [How Claude remembers your project（Claude Code Docs）](https://code.claude.com/docs/en/memory)

**【本庫】**

- [Claude-Context](Claude-Context.md)、[Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md)、[Claude-Coredump-Wiki](Claude-Coredump-Wiki.md)、[Agentic-Engineering](Agentic-Engineering.md)、[Long-Context-Note](Long-Context-Note.md)

### 105.3 Skill 與 MCP

**【官方】（只讀到搜尋摘要）**

- [Agent Skills overview（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Equipping agents for the real world with Agent Skills（Anthropic Engineering）](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)
- [Model Context Protocol 規格](https://modelcontextprotocol.io/specification)、[2025-11-25 架構](https://modelcontextprotocol.io/specification/2025-11-25/architecture)
- [Agent Skills（OpenAI Codex）](https://developers.openai.com/codex/skills)、[Customization（OpenAI Codex）](https://developers.openai.com/codex/concepts/customization)

**【第三方】與【論文】（只讀到搜尋摘要）**

- [MCP Security Cheat Sheet（OWASP）](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet)
- [MCP tools: attack vectors and defense recommendations（Elastic Security Labs）](https://www.elastic.co/security-labs/mcp-tools-attack-defense-recommendations)
- MCP client 對惡意工具描述的偵測：[arXiv 2603.22489](https://arxiv.org/abs/2603.22489)（標題未核對）

**【本庫】**

- [Claude-Context](Claude-Context.md) §六、[Claude-Code-Skills](Claude-Code-Skills.md)、[Claude-Code-CLI](Claude-Code-CLI.md) 十八、[Enterprise-AI-Integration](Enterprise-AI-Integration.md) 六、[Claude-Plugin-Internal](Claude-Plugin-Internal.md)、[CodeX-CLI](CodeX-CLI.md)

### 105.4 RAG 與 Skill

**【論文】（只讀到搜尋摘要）**

- RAG：Lewis 等，*Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*（2020）：[arXiv 2005.11401](https://arxiv.org/abs/2005.11401)
- PoisonedRAG：Zou 等，*PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models*（USENIX Security 2025）：[arXiv 2402.07867](https://arxiv.org/abs/2402.07867)

**【官方】（只讀到搜尋摘要）**

- [Contextual Retrieval（Anthropic）](https://www.anthropic.com/news/contextual-retrieval)

**【第三方】（搜尋結果摘要，來源多為部落格，沒有開啟全文）**

- 關於 agentic search 與 RAG 的討論，例如 [Why grep beat embeddings in our SWE-bench agent](https://jxnl.co/writing/2025/09/11/why-grep-beat-embeddings-in-our-swe-bench-agent-lessons-from-augment/)

**【本庫】**

- [Enterprise-AI-Integration](Enterprise-AI-Integration.md) §五、§6.2、[Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md) §5.3、[Post-Training](Post-Training.md)、[Long-Context-Note](Long-Context-Note.md)

### 105.5 Skill 與 Subagent

**【官方】（只讀到搜尋摘要）**

- [Subagents（Claude Code Docs）](https://code.claude.com/docs/en/sub-agents)
- [Subagents in the SDK（Claude Agent SDK Docs）](https://code.claude.com/docs/en/agent-sdk/subagents)
- [How we built our multi-agent research system（Anthropic Engineering）](https://www.anthropic.com/engineering/multi-agent-research-system)

**【本庫】**

- [Claude-Context](Claude-Context.md) §5.6、§6、[Claude-Agent](Claude-Agent.md) §1.1、[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §五、[Claude-Code-CLI](Claude-Code-CLI.md)、[Claude-Code-Skills](Claude-Code-Skills.md)、[CodeX-Agent](CodeX-Agent.md)

### 105.6 Skill 與 Hook

**【官方】（只讀到搜尋摘要）**

- [Hooks reference（Claude Code Docs）](https://code.claude.com/docs/en/hooks)、[Hooks guide（Claude Code Docs）](https://code.claude.com/docs/en/hooks-guide)
- [Hooks in the SDK（Claude Agent SDK Docs）](https://code.claude.com/docs/en/agent-sdk/hooks)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [Weaponizing Claude Code Hooks: Building a C2 Through The Skill Lifecycle（BeyondTrust）](https://www.beyondtrust.com/blog/entry/claude-code-hooks-c2-skill-security)
- [What is Claude Code Security?（Palo Alto Networks）](https://www.paloaltonetworks.com/cyberpedia/what-is-claude-code-security)

**【本庫】**

- [Claude-Code-CLI](Claude-Code-CLI.md) 十七、[Claude-Context](Claude-Context.md) §六、[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §九、[Claude-React](Claude-React.md) §5、[Claude-Code-Skills](Claude-Code-Skills.md)、[Agentic-Engineering](Agentic-Engineering.md)、[CodeX-CLI](CodeX-CLI.md)

### 105.7 Skill 與 Plugin

**【官方】（只讀到搜尋摘要）**

- [Plugins 概覽（Claude Code Docs）](https://code.claude.com/docs/en/plugins)、[Plugins reference（Claude Code Docs）](https://code.claude.com/docs/en/plugins-reference)
- [Plugin 安全（Claude Code Docs）](https://code.claude.com/docs/en/plugins/security)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [Hijacking Claude Code via injected marketplace plugins（PromptArmor）](https://promptarmor.com/resources/hijacking-claude-code-via-injected-marketplace-plugins)
- [Securing Claude Code plug-ins: best practices and repository security（Red Hat Developer）](https://developers.redhat.com/articles/2026/08/18/securing-claude-code-plug-ins-best-practices-repository-security)（二手轉述）

**【本庫】**

- [Claude-Plugin-Internal](Claude-Plugin-Internal.md)、[Claude-Context](Claude-Context.md) §六、[Claude-Code-Skills](Claude-Code-Skills.md)、[Claude-Code-CLI](Claude-Code-CLI.md)、[CodeX-CLI](CodeX-CLI.md) 十二

### 105.8 Skill 與 CLAUDE.md

**【官方】（只讀到搜尋摘要）**

- [How Claude remembers your project（Claude Code Docs）](https://code.claude.com/docs/en/memory)
- [CLAUDE.md（Claude Code Docs）](https://code.claude.com/docs/en/claude-md)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [What actually belongs in CLAUDE.md, and what to move to skills, hooks, or docs（DEV Community）](https://dev.to/rulestack/what-actually-belongs-in-claudemd-and-what-to-move-to-skills-hooks-or-docs-34id)
- [Claude Code skills and CLAUDE.md: how they fit together（DEV Community）](https://dev.to/0xmariowu/claude-code-skills-and-claudemd-how-they-fit-together-97o)

**【本庫】**

- [Claude-Context](Claude-Context.md) §二、§四、§五、§六、[Claude-Code-Skills](Claude-Code-Skills.md)、[Claude-Plugin-Internal](Claude-Plugin-Internal.md) §一、[Agentic-Engineering](Agentic-Engineering.md)、[CodeX-CLI](CodeX-CLI.md)

### 105.9 Skill 與 Memory

**【官方】（只讀到搜尋摘要）**

- [Memory tool（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
- [How Claude remembers your project（Claude Code Docs）](https://code.claude.com/docs/en/memory)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [Claude's Memory Tool: Files, Not a Bigger Context Window（Level Up Coding）](https://levelup.gitconnected.com/claudes-memory-tool-files-not-a-bigger-context-window-bc3f079d2521)

**【本庫】**

- 第 11 到 17 節、[Claude-Context](Claude-Context.md) §四、§五、[Claude-Code-Skills](Claude-Code-Skills.md)、[Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md)、[Agentic-Engineering](Agentic-Engineering.md)

### 105.10 Skill 與 Workflow

**【官方】**

- [Run workflows（Claude Code Docs）](https://code.claude.com/docs/en/workflows)（本次有開啟，經抓取工具摘要）
- [Introducing dynamic workflows in Claude Code（Claude 部落格）](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)（只讀到搜尋摘要）
- [Dynamic workflows（Claude 更新日誌）](https://claude.com/changelog/claude-code-dynamic-workflows)（只讀到搜尋結果標題）
- Anthropic〈Building effective agents〉：見第 105.1 節

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [Dynamic workflows in Claude Code（InfoQ）](https://infoq.com/news/2026/06/dynamic-workflows-claude-code)

**【本庫】**

- 第 8 節、[Claude-Agent](Claude-Agent.md) §1.4 與 §2、[Claude-Code-CLI](Claude-Code-CLI.md)、[Claude-Context](Claude-Context.md) §六、[Claude-Plugin-Internal](Claude-Plugin-Internal.md)、[CodeX-Agent](CodeX-Agent.md)、[AI-Agent-Frameworks](AI-Agent-Frameworks.md)

### 105.11 Skill 與 Command

**【官方】（本次有開啟，部分為摘要）**

- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)（`/docs/en/slash-commands` 為相同內容）
- [Commands（Claude Code Docs）](https://code.claude.com/docs/en/commands)
- [Plugins reference（Claude Code Docs）](https://code.claude.com/docs/en/plugins-reference)

**【官方】Codex（只讀到搜尋結果摘要，沒有開啟）**

- [Custom Prompts（OpenAI Developers）](https://developers.openai.com/codex/custom-prompts)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [Why did Anthropic merge slash commands into skills?（DEV Community）](https://blog.devgenius.io/why-did-anthropic-merge-slash-commands-into-skills-4bf6464c96ca)
- [Skills vs Custom Commands in Claude Code（個人筆記）](https://dangquan1402.github.io/llm-engineering-notes/2026/04/03/skills-vs-custom-commands.html)
- [Migrating Custom Prompts to Skills（Daniel Vaughan）](https://codex.danielvaughan.com/2026/04/10/migrating-custom-prompts-to-skills/)

**【本庫】**

- 第 18 到 23 節、第 39 到 43 節、[Claude-Code-CLI](Claude-Code-CLI.md) 三與十七、[Claude-Plugin-Internal](Claude-Plugin-Internal.md)、[Claude-Context](Claude-Context.md) §六、[CodeX-CLI](CodeX-CLI.md)

### 105.12 Skill 與 Rule

**【官方】（本次有開啟，部分為摘要）**

- [How Claude remembers your project（Claude Code Docs，memory 頁面）](https://code.claude.com/docs/en/memory)（前約 4 萬字元逐字，其餘為摘要）
- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)（前約 4 萬字元逐字，其餘為摘要）

**【本庫】**

- 第 44 到 48 節、第 34 到 38 節、第 59 到 63 節、[Claude-Context](Claude-Context.md) §四到§六、[Claude-Plugin-Internal](Claude-Plugin-Internal.md)、[Context-Debugging](Context-Debugging.md)

### 105.13 Skill 與 Settings

**【官方】（本次有開啟，部分為摘要）**

- [Claude Code settings（Claude Code Docs）](https://code.claude.com/docs/en/settings)（完整逐字）
- [Configure permissions（Claude Code Docs）](https://code.claude.com/docs/en/permissions)（前約 82% 逐字，其餘為摘要）
- [Settings reference（Claude Code Docs）](https://code.claude.com/docs/en/settings-reference)（只讀到前約 4 萬字元的索引表）

**【官方】Codex（只讀到 GitHub 上的指標頁，官方網站連不上）**

- [docs/config.md（openai/codex）](https://github.com/openai/codex/blob/main/docs/config.md)

**【本庫】**

- 第 19 到 23 節、第 34 到 38 節、第 39 到 43 節、第 44 到 48 節、第 64 到 68 節、[Claude-Context](Claude-Context.md) §四到§六、[Claude-Code-CLI](Claude-Code-CLI.md)、[CodeX-CLI](CodeX-CLI.md) 第十七節、[Context-Debugging](Context-Debugging.md)

### 105.14 Skill 與 Tool

**【官方】（本次有開啟，部分為摘要）**

- [Tools reference（Claude Code Docs）](https://code.claude.com/docs/en/tools-reference)（前約 4 萬字元逐字，其餘為摘要）
- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)（前約 4 萬字元逐字，其餘為摘要）
- [Tool use with Claude：overview（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)（完整讀到）

**【本庫】**

- 第 2.3 節、第 18 到 23 節、第 29 到 33 節、第 34 到 38 節、第 69 到 73 節、[Claude-Code-CLI](Claude-Code-CLI.md) 的 Tool Search、[Claude-Context](Claude-Context.md)、[Context-Debugging](Context-Debugging.md)

### 105.15 Skill 與 Prompt

**【官方】（本次有開啟，部分為摘要）**

- [CLI reference（Claude Code Docs）](https://code.claude.com/docs/en/cli-reference)（完整逐字）
- [How Claude remembers your project（Claude Code Docs，memory 頁面）](https://code.claude.com/docs/en/memory)（完整逐字）
- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)（前約 8 萬字元逐字）
- [Prompting best practices（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)（前約 4 萬字元逐字）

**【本庫】**

- 第 44 到 48 節、第 59 到 63 節、第 64 到 68 節、第 74 到 78 節、[Claude-Context](Claude-Context.md) §六、[Claude-Code-CLI](Claude-Code-CLI.md) 的 System Prompt 旗標、[Context-Debugging](Context-Debugging.md)

### 105.16 Skill 與 Agent

**【官方】（本次都完整讀到）**

- [How Claude Code works（Claude Code Docs）](https://code.claude.com/docs/en/how-claude-code-works)
- [Agent loop（Claude Agent SDK 文件）](https://code.claude.com/docs/en/agent-sdk/agent-loop)
- [Agent Skills in the SDK（Claude Agent SDK 文件）](https://code.claude.com/docs/en/agent-sdk/skills)
- [Building effective agents（Anthropic Engineering）](https://www.anthropic.com/engineering/building-effective-agents)
- [Equipping agents for the real world with Agent Skills（Anthropic Engineering）](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

**【本庫】**

- 第 1 到 10 節、第 8.1 節、第 29 到 33 節、第 54 到 58 節、第 74 到 83 節、[Claude-Agent](Claude-Agent.md)、[AI-Agent-Frameworks](AI-Agent-Frameworks.md)、[Context-Debugging](Context-Debugging.md)

### 105.17 Skill 與 Model

**【官方】（本次有開啟，部分為摘要）**

- [Skill authoring best practices（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)（完整逐字）
- [Model configuration（Claude Code Docs）](https://code.claude.com/docs/en/model-config)（前約 4 萬字元逐字，其餘為摘要）
- [Create custom subagents（Claude Code Docs）](https://code.claude.com/docs/en/sub-agents)（前約 4 萬字元逐字，其餘為摘要）
- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)（`model`、`effort` 欄位只讀到摘要）

**【本庫】**

- 第 29 到 33 節、第 69 到 73 節、第 84 到 88 節、[Claude-Model](Claude-Model.md)、[OpenAI-Model](OpenAI-Model.md)、[Claude-Code-CLI](Claude-Code-CLI.md)、[CodeX-CLI](CodeX-CLI.md)、[Context-Debugging](Context-Debugging.md)

### 105.18 Skill 與 Context

**【官方】（本次完整讀到）**

- [Explore the context window（Claude Code Docs）](https://code.claude.com/docs/en/context-window)
- [Manage costs effectively（Claude Code Docs）](https://code.claude.com/docs/en/costs)
- [Extend Claude with skills（Claude Code Docs）](https://code.claude.com/docs/en/skills)（兩段逐字讀完）
- [Effective context engineering for AI agents（Anthropic Engineering）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

**【本庫】**

- 第 19 到 23 節、第 44 到 48 節、第 79 到 83 節、第 89 到 93 節、[Claude-Context](Claude-Context.md)、[Context-Debugging](Context-Debugging.md)、[Long-Context-Note](Long-Context-Note.md)、[Claude-Code-Skills](Claude-Code-Skills.md)

### 105.19 Skill 與 Instruction

**【官方】（本次有開啟，部分為摘要）**

- [Output styles（Claude Code Docs）](https://code.claude.com/docs/en/output-styles)（完整逐字）
- [How Claude remembers your project（Claude Code Docs，memory 頁面）](https://code.claude.com/docs/en/memory)（前約 4 萬字元逐字，其餘為摘要）
- [Create custom subagents（Claude Code Docs）](https://code.claude.com/docs/en/sub-agents)（前約 4 萬字元逐字，其餘為摘要）

**【本庫】**

- 第 19 到 23 節、第 29 到 33 節、第 44 到 48 節、第 64 到 68 節、第 79 到 83 節、[Claude-Context](Claude-Context.md)、[Context-Debugging](Context-Debugging.md)
