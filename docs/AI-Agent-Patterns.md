# AI Agent 的運作模式：ReAct 與相關模式的比較與選擇

> 資料日期：2026-12-06  
> 範圍：LLM agent 的**運作模式**（推理與行動怎麼組合）：ReAct 與它的前後左右，包含推理強化、先規劃、反思與修正、搜尋、程式碼當行動，以及系統層的工作流程、多 agent 與圖。不是產品清單；產品與平行工作方式見 [Claude-Agent](Claude-Agent.md)。  
> 讀法：**【論文】** 取自原論文的搜尋結果摘要（**我沒有開啟論文全文**）；**【官方】** 取自 Anthropic〈Building effective agents〉的搜尋結果摘錄，或 claude-api 技能文件；**【本庫】** 取自本庫已整理的文件；**【整理】** 是我的歸納與比較；**【推論】** 是我的類推；**【未驗證】** 是我憑記憶寫的，沒有查證。  
> ⚠️ **「所有模式」做不到。** 這裡收的是文獻與實務上常被命名的模式，不保證完整；領域變動快，之後會有新的名稱。**各模式沒有跨模式的實測比較**，論文數字都是**當時模型與基準**的結果，不能直接搬到現在的模型。

## 先看結論

- **ReAct 是基礎**：模型先想（Thought）、做一個動作（Action）、看結果（Observation），再想下一步，迴圈到完成（第 2 節）。現在常見的「工具呼叫迴圈」本質上就是它的原生版本（【推論】，第 2.3 節）。
- **其他模式大多是在 ReAct 外面加東西**：加**計畫**（Plan-and-Execute、ReWOO、LLMCompiler）、加**反思**（Self-Refine、Reflexion、評審循環）、加**搜尋**（ToT、LATS）、換**行動的形式**（CodeAct），或改成**由程式碼組合**（工作流程、多 agent、Graph）。
- **能事先寫死流程，就不要用自由的 agent 迴圈**：Anthropic 的建議是從簡單開始，需要時才增加複雜度（【官方】）。
- **每多一種機制，就多一種成本與失敗方式**：模型呼叫變多、延遲變長、要有可靠的成敗訊號才能反思、搜尋要能評分。選擇方式見第 9 節的決策圖。
- **護欄不能省**：最大輪數、成本預算、重複動作偵測、高風險動作的人工核准（【建議】，第 2.4 節）。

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

### 2.2 一個示意

【示意，不是實際輸出】任務是「這個 crash 以前出現過嗎？」：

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

## 11. 驗證說明與限制

- 資料日期 2026-12-06。**這份是整理，不是實驗**；我沒有實作或實測任何模式，也沒有跨模式的比較數據。
- **論文結果只來自搜尋結果的摘要**，我沒有開啟論文全文；數字是**該論文當時的模型與基準**（多為 2022 到 2024 年的模型）的報告，不能直接推到現在的模型。
- **Anthropic〈Building effective agents〉**只讀到搜尋結果的摘錄，沒有開啟全文；頁面本身註明部分內容已過時。
- **LangGraph** 的描述來自搜尋結果的摘要，沒有開啟官方文件全文。
- **【未驗證】**：ReAct 的「結束也是一種動作」、Act-only 是 ReAct 論文的對照組之一，是憑記憶寫的。MetaGPT 的搜尋沒有取得結果，所以沒有收錄。
- **API 對應與 Claude 的做法**取自 claude-api 技能文件，模型與參數變動快，請以官方文件為準。
- **「所有模式」沒有做到**：這裡收的是常被命名的模式；沒有涵蓋如 Toolformer 這類訓練導向的方法、各種針對特定領域的 agent 架構，以及之後新出現的名稱。
- 比較表與決策圖是我的歸納（【整理】），**你們的場景可能需要不同的取捨**。

---

## 12. 參考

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
