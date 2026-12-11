# 偵錯送給 LLM 的 Context：Claude Code 與 Codex 看得到什麼

> 資料日期：2026-12-11  
> 範圍：Claude Code 與 OpenAI Codex CLI，**我們能不能看到最後送給模型的 context**、各用什麼機制、能看到到什麼程度、有什麼限制與風險，以及兩者共通的做法（logging proxy）；另有一節給「很多人、很多專案、各自放 skill 與 markdown」的情境（第 5.4 節）。不是教學，也不含 OpenTelemetry 後端（Grafana、Datadog 等）的建置；context 怎麼組成見 [Claude-Context](Claude-Context.md)，指令與旗標見 [Claude-Code-CLI](Claude-Code-CLI.md) 與 [CodeX-CLI](CodeX-CLI.md)。  
> 讀法：**【官方】** 取自 Claude Code 官方文件頁面。**這份文件有開啟 `code.claude.com` 的 monitoring-usage、cli-reference、env-vars、context-window 四頁，但都是透過抓取工具回傳的內容：部分是逐字文字，部分是工具的摘要，後者我會標「摘要」**；**這個環境連不上 `developers.openai.com`（網域無法解析），所以 Codex 的官方頁面我一頁都沒有開啟**，Codex 的內容只來自搜尋結果摘要與本庫已整理的文件。**【第三方】** 取自 GitHub issue、部落格與廠商頁面的搜尋摘要（**沒有開啟全文**）。**【本庫】** 取自本庫已整理的文件。**【整理】** 是我的歸納；**【建議】** 是我的設計建議，**沒有實測**；**【推論】** 是我的類推；**【未驗證】** 是沒有查到或互相矛盾、沒有解決的部分。  
> ⚠️ **我沒有實際用這些機制抓過請求。** 沒有執行過 `OTEL_LOG_RAW_API_BODIES`、`codex debug prompt-input` 或任何 proxy；所有設定都是依文件整理的示意。這兩個產品更新很快，變數名稱、版本與行為請以現行官方文件為準。Codex 的部分可信度較低，見第 9 節。

## 先看結論

- **Claude Code 有官方的方式看到完整請求本體**：把 `OTEL_LOG_RAW_API_BODIES` 設為 `1`（內嵌在 log 事件，超過 60 KB 截斷）或 `file:<目錄>`（寫成未截斷的檔案），就會輸出完整的 Messages API 請求與回應 JSON，內容含 system prompt、每一輪對話與工具結果；extended thinking 的內容會被遮蔽（第 2.4 節）。
- **`/context` 只是分類用量，不是原文**：它告訴你各類別占多少、載入了哪些 CLAUDE.md 與 auto memory 檔，但官方頁面**沒有說**它與實際送出的內容逐位元一致，官方自己的說明還寫「圖示用的是代表性數字」（第 2.1 節）。
- **`--debug`、`--debug-file` 與逐字稿不是請求本體**：debug 可以看過程；官方頁面**沒有說** debug 或 `--verbose` 是否印出完整請求；逐字稿是用來 resume 的對話記錄（第 2.2 節）。
- **Codex 沒有查到對等的內建做法**：`codex debug prompt-input` 輸出「模型可見的 prompt input list」，標為實驗性；GitHub 上的回報指出它缺基底指示、也可能與真實回合不同；`[otel]` 設定與 `codex exec --json` 給的是事件，不是請求本體（第 3 節；來源為搜尋摘要）。
- **兩者共通的最後手段是 logging proxy**：把 API 請求導到你控制的代理，看到的就是實際送出的內容（第 5.2 節，【建議】，沒有實測）。
- **多人多專案時，最後的 context 因 session 而異**：工作目錄、個人設定、plugin 與 `--add-dir` 都會改變組合；所有負責人的 skill 描述共用約 1% 的 context 預算，最少用的先被截掉；同名會互相遮蔽。要確定只能抓請求原文；`/context all` 與 `--safe-mode` 對照可以先估計（第 5.4 節）。
- **這些輸出會含整段對話、程式碼與機密**：raw bodies 官方明說「可含整個對話歷史」；先決定保存位置與期限再開（第 6 節）。
- **官方頁面彼此有出入的地方我沒有解決**：例如 system prompt 事件需要哪些追蹤開關（第 2.4 節、第 9 節）。

---

## 1. 一句話：你想看的是哪一層

![圖：看得到多少的四個層次：第一層組成與用量（Claude Code 的 /context、Codex 的 /status），第二層逐字稿與 log（逐字稿、debug-file、session 檔、RUST_LOG），第三層結構化事件（OTel 事件、exec --json），第四層請求本體（OTEL_LOG_RAW_API_BODIES、debug prompt-input 預覽、logging proxy）；越上面越接近實際送出](figures/context-debug-ladder.svg)

「我想看最後送給 LLM 的 context」其實有四種不同的需求，答案不同：

| 層次 | 你想知道 | Claude Code | Codex | 能看到的程度 |
|---|---|---|---|---|
| ① 組成與用量 | context 用了多少、被什麼占 | `/context` | `/status` | 分類與數量，不是原文 |
| ② 逐字稿與 log | 這次 session 發生了什麼 | 逐字稿、`--debug-file` | session 檔、`RUST_LOG` | 過程；是否含完整請求**未明載** |
| ③ 結構化事件 | 每次請求、工具呼叫的紀錄 | OTel 事件與追蹤 | `[otel]`、`codex exec --json` | 要開旗標才含提示與工具細節 |
| ④ 請求本體 | 實際送出的是什麼 | `OTEL_LOG_RAW_API_BODIES` | `debug prompt-input`（預覽）| Claude Code：完整請求 JSON；Codex：渲染後的預覽 |

【整理】第四層以上，只有 **logging proxy** 看到的是真正送出的 bytes（第 5.2 節）；其餘都是工具自己產生的紀錄或預覽。

---

## 2. Claude Code

### 2.1 `/context`：組成與用量

【官方】context-window 頁面（完整讀到）：執行 `/context` 可看到「依類別的即時分解與優化建議，包含載入了哪些 CLAUDE.md 與 auto memory 檔案」；在全螢幕模式下，`/context all` 顯示逐檔清單。本庫另記錄 `/context all` 可看每個已載入 MCP 工具用了多少 token（【本庫】[Claude-Context](Claude-Context.md)）。

【官方】同頁說明啟動時載入的東西：CLAUDE.md、auto memory、MCP 工具名稱與 skill 描述都會進 context；AGENTS.md 可取代 CLAUDE.md；輸出風格與 `--append-system-prompt` 的文字也會加進來。頁面的示意表依序列出：system prompt、auto memory（`MEMORY.md`）、環境資訊、MCP 工具名稱、skill 描述、`~/.claude/CLAUDE.md`、專案 CLAUDE.md，再來是你的第一個提示；**頁面明說這些數字是示意（representative），沒有保證這個順序**。

【第三方】GitHub 上有 issue 指出 `/context` 呈現的是 Claude Code「打算注入」的內容，無法確認實際到達 API 的內容（搜尋摘要，我沒有開啟 issue）。

【整理】所以 `/context` 適合回答「哪一類占最多」，**不適合當作「最後送出的是什麼」的證據**。

### 2.2 逐字稿與 debug log

- **逐字稿**（【本庫】[Claude-Context](Claude-Context.md) §三）：`~/.claude/projects/<project>/<session-id>.jsonl`，預設保留 30 天（`cleanupPeriodDays`）；本庫的說明是「只有 `--resume`／`--continue` 時還原對話」。**它是否包含 system prompt 與工具定義，本庫沒有說**；我的推測是不含（【推論】，沒有核對）。`CLAUDE_CODE_SKIP_PROMPT_HISTORY` 可停止把 transcript 寫到磁碟（【官方】env-vars 頁面摘要）。
- **`--debug [類別]`**（【官方】cli-reference 逐字）：啟用 debug 模式，可過濾類別，例如 `--debug='mcp,startup'` 或 `--debug='!mcp'`；**過濾只在 `=` 形式生效**，用空格分隔會開啟 debug 但不過濾。頁面只出現 `mcp` 與 `startup` 兩個例子，**我沒有找到完整的類別清單**。
- **`--debug-file <path>`**（【官方】逐字）：把 debug log 寫到指定路徑，隱含啟用 debug，優先於 `CLAUDE_CODE_DEBUG_LOGS_DIR`。env-vars 頁面摘要：該變數預設是 `~/.claude/debug/<session-id>.txt`，且 debug 模式要另外開；`CLAUDE_CODE_DEBUG_LOG_LEVEL` 可設 `verbose`、`debug`（預設）、`info`、`warn`、`error`，`verbose` 多出「高流量診斷，例如完整的 status line 指令輸出」。
- **`--verbose`**（【官方】摘要）：顯示完整的逐回合輸出。
- **官方頁面沒有說 debug 或 verbose 會不會印出完整 API 請求本體或 system prompt**（【未驗證】）。monitoring 頁面只把 `--debug-file` 當作排查遙測設定的工具（找 `[3P telemetry]` 錯誤）。
- **事件流**（【本庫】[Claude-Code-CLI](Claude-Code-CLI.md)）：`-p --output-format stream-json --verbose`，可加 `--include-partial-messages`、`--include-hook-events`；這是對話與 hook 事件，不是請求本體。

### 2.3 `--system-prompt-snapshot`：system prompt 只算一次

【官方】cli-reference 摘要：預設在對話的**第一次請求**時建好 system prompt（含 `--system-prompt` 等旗標的文字）並**記錄在 session 裡**，之後的請求（含 `--resume`、`--continue`）原樣重用，直到壓縮；傳 `off` 則每次請求都重建（需要 v2.1.257 以上）。`--bare` 模式下預設不記錄。【本庫】[Claude-Code-CLI](Claude-Code-CLI.md) 也有同樣的說明。

【整理】這表示 system prompt 在一個對話裡通常是穩定的；**記錄存在哪裡、能不能讀出來，頁面沒有說**（【未驗證】）。要看它的內容，目前能確定的是下一節的 OTel 做法。

### 2.4 OpenTelemetry：事件、追蹤與請求本體

這是 Claude Code **官方文件載明**、最接近「看最後送出什麼」的機制。以下取自 monitoring-usage 頁面（【官方】；頁面很長，其中一部分我只讀到工具摘要，下面標「摘要」處不是逐字）。

**啟用**（逐字）：`CLAUDE_CODE_ENABLE_TELEMETRY=1`，再設 `OTEL_METRICS_EXPORTER`（`otlp`、`prometheus`、`console`、`none`）與 `OTEL_LOGS_EXPORTER`（`otlp`、`console`、`none`）；OTLP 另有 `OTEL_EXPORTER_OTLP_PROTOCOL`、`OTEL_EXPORTER_OTLP_ENDPOINT` 與 headers。要在受管設定的 `env` 設定；**repo 的 `.claude/settings.json` 與 `settings.local.json` 不能開啟遙測、指定目的地或擷取內容**（逐字）。**Bash、hook 與 MCP server 這些子行程不會繼承 `OTEL_*` 變數**（逐字）。

**內容旗標（全部預設關閉）**：

| 變數 | 作用 |
|---|---|
| `OTEL_LOG_USER_PROMPTS=1` | 記錄使用者提示的內容 |
| `OTEL_LOG_ASSISTANT_RESPONSES` | 記錄回應文字；未設時沿用 `OTEL_LOG_USER_PROMPTS`；設 `0` 保持遮蔽（摘要） |
| `OTEL_LOG_TOOL_DETAILS=1` | 記錄工具參數與輸入：Bash 指令、MCP 與工具名稱、skill 名稱 |
| `OTEL_LOG_TOOL_CONTENT=1` | 在 `tool.output` span 事件記錄工具內容；**需要追蹤**；超過 60 KB 截斷 |
| `OTEL_LOG_RAW_API_BODIES` | 輸出完整的 Anthropic Messages API 請求與回應 JSON，成為 `api_request_body` 與 `api_response_body` 事件 |

頁面的隱私聲明（逐字）：「Spans redact user prompt text, tool input details, and tool content by default.」

**`OTEL_LOG_RAW_API_BODIES` 的細節**（官方文字；其中 thinking 遮蔽取自摘要）：

- 值為 `1`：本體內嵌在 log 事件，**超過 60 KB 截斷**（`CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH`，預設 61,440）。
- 值為 `file:<目錄>`：**未截斷**的檔案寫在磁碟，事件裡附 `body_ref` 路徑；版本紀錄提到 v2.1.274 加了 raw body 的 `index.jsonl`。
- 警告（逐字）：「Bodies can include the entire conversation history.」啟用它也等於同意其他三個內容旗標所揭露的一切。
- 請求與回應本體中，**extended thinking 的內容會被遮蔽**（摘要）。
- 官方 env-vars 頁面我只讀到前面一部分，**沒有找到**這個變數；GitHub 上有 issue 指出文件對它的說明不足（搜尋摘要）。

設定的示意（【建議】，**我沒有執行過**，只依上面的文字拼成）：

```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_LOGS_EXPORTER=console              # 或 otlp，視你的收集端
export OTEL_LOG_RAW_API_BODIES=file:/secure/path/claude-bodies
```

**事件與關聯**（摘要）：事件名稱包含 `claude_code.user_prompt`、`api_request`、`api_error`、`api_request_body`、`api_response_body`、`system_prompt`、`tool_result`、`tool_decision` 等；用 `prompt.id`、`request_id`、`tool_use_id` 串起來，依 `event.timestamp` 排序（`event.sequence` 只當同時間的排序依據）。**`api_request` 與 `system_prompt` 事件的完整欄位表，我沒有讀到。**

**追蹤（beta）**（逐字）：要同時設 `CLAUDE_CODE_ENABLE_TELEMETRY=1` 與 `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`，再設 `OTEL_TRACES_EXPORTER`。span 樹是 `claude_code.interaction` 底下有 `claude_code.llm_request`（含 `model`、`input_tokens`、`output_tokens`、`cache_read_tokens`、`cache_creation_tokens`、`ttft_ms`、`stop_reason`、`request_id` 等）、`claude_code.hook` 與 `claude_code.tool`。

**互相矛盾、我沒有解決的地方**（【未驗證】）：搜尋摘要說 `claude_code.system_prompt` 事件要在詳細追蹤加 `OTEL_LOG_USER_PROMPTS=1` 時才送出完整 system prompt，並在第一次送出每種不同的 system prompt 時與壓縮之後再送；抓取工具對頁面的摘要則說詳細追蹤還需要 `ENABLE_BETA_TRACING_DETAILED=1` 與 `BETA_TRACING_ENDPOINT`，並說互動式 CLI 要經組織白名單；但頁面逐字的追蹤段落沒有提到這兩個變數。**要靠 system prompt 事件之前，請先對照現行官方頁面。**

### 2.5 導向 proxy 與其他相關變數

- **`ANTHROPIC_BASE_URL`**（【官方】env-vars 逐字）：「Override the API endpoint to route requests through a proxy or gateway.」自 v2.1.196 起，指向 `api.anthropic.com` 以外的主機時會停用 Remote Control。monitoring 頁面只提到：追蹤的 `traceparent` 標頭只在它未設定或指向 Anthropic API 時送出，自訂 proxy 要設 `CLAUDE_CODE_PROPAGATE_TRACEPARENT=1`；**頁面沒有把它寫成「檢視請求的做法」**。
- **其他相關變數**（【官方】env-vars 摘要，未逐字核對）：`CLAUDE_CODE_EXTRA_BODY`（把 JSON 合併進模型請求本體的最上層）、`CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT`（選完整或較短的 system prompt）、`CLAUDE_CODE_ATTRIBUTION_HEADER`（省略 system prompt 開頭的署名區塊）、`CLAUDE_CODE_SHELL_PREFIX`（包裝 shell 指令，「適合記錄或稽核」）、`ANTHROPIC_CUSTOM_HEADERS`（請求加自訂標頭，逐字）。
- **Anthropic 自己的遙測不是這個**：本庫整理的 `DISABLE_TELEMETRY=1` 關的是回報給 Anthropic 的使用指標（不含程式碼與提示詞，【本庫】[Claude-Context](Claude-Context.md) §七）；本節的 OTel 是**你自己設定目的地**的匯出（【推論】，依 monitoring 頁面的設定方式）。

---

## 3. Codex

⚠️ **本節可信度較低**：`developers.openai.com` 在這個環境連不上，我沒有開啟任何一頁 Codex 官方文件；內容只有【本庫】已整理的指令表，以及【第三方】搜尋結果摘要（多為 GitHub issue 與廠商整合頁）。請以現行官方文件為準。

- **`codex debug prompt-input`**（【本庫】[CodeX-CLI](CodeX-CLI.md) §十三：「將模型可見的 prompt input list 以 JSON 輸出」）。搜尋結果顯示它出現在官方 developer commands 頁面：標為**實驗性**，輸出渲染後的 prompt input list（可加提示與圖片），建議用在偵錯指示探索、session context 或 prompt 組裝（【官方】搜尋摘要，我沒有開啟頁面）。
- **已知落差**（【第三方】GitHub issue 與回報，搜尋摘要，沒有開啟全文）：
  - 輸出只有 `prompt.input`，**丟掉 `base_instructions`**，所以基底 prompt 不會出現在這個預覽裡。
  - 只接受 `-c`、`--enable`、`--disable`、`-i`，無法重現像 `--ephemeral` 的旗標。
  - 與真實回合有差：有回報說換行字元被正規化（CRLF 變 LF），而 `codex exec` 會送原樣；另一個回報懷疑多 agent 旗標的套用方式與真實回合不同。
  - 另有回報指出 CLI 會在固定 prompt 周圍加自己的 developer 訊息（skills 清單、多 agent 角色、環境 context）。
  - 要求「完整 prompt 快照」的提案（issue #35706）只是上游的需求，**沒有出貨**。
- **`codex exec --json`**（【本庫】）：以 JSONL 輸出事件流，用來給腳本消費，不是請求本體；`--ephemeral` 不保存 session 檔。
- **session 檔與 log**（【本庫】[CodeX-CLI](CodeX-CLI.md)）：`CODEX_HOME` 是狀態根目錄，含 config、auth、logs、sessions、skills；`RUST_LOG` 調整 CLI 與 app-server 的 log 過濾與詳細度。**這些是否含完整請求，本庫與我查到的資料都沒有說**（【未驗證】）。
- **`/status`**（【本庫】）：顯示 session 設定與 token 用量。
- **`[otel]` 設定**（【第三方】廠商與部落格頁面的搜尋摘要）：在 `~/.codex/config.toml` 的 `[otel]` 表；`log_user_prompt` 控制是否在 `codex.user_prompt` 事件包含提示內容（預設遮蔽，事件含 `prompt_length`）；logs、traces、metrics 各有 exporter 設定；有來源說專案內的 config 不能設 `log_user_prompt`。`codex.api_request` 事件的欄位清單**沒有查到**。有部落格提醒：即使不記提示，**工具結果仍可能被匯出，內容可能含檔案內容**，建議在收集端做遮蔽（【第三方】，單一來源）。
- **沒有查到內建的「記錄送出請求」選項**：搜尋結果裡沒有任何來源說 Codex 有。一個關於「Codex 的 API 活動沒有出現在 platform.openai.com/logs」的 issue 已被關閉為不處理（【第三方】，搜尋結果標題與摘要）。

---

## 4. 逐項比較

![圖：Claude Code 與 Codex 能看到什麼：Claude Code 有 /context 看分類用量、OTEL_LOG_RAW_API_BODIES 輸出完整請求與回應 JSON、debug-file 與逐字稿看過程；Codex 有 /status、debug prompt-input 預覽（實驗性、缺基底指示）、otel 與 exec json 事件；共同的最後手段是 logging proxy](figures/context-debug-compare.svg)

【整理】依上面整理，沒有實測；Codex 欄位多來自搜尋摘要。

| 面向 | Claude Code | Codex |
|---|---|---|
| 看分類用量 | `/context`（官方，示意性數字） | `/status`（本庫） |
| 官方載明的請求本體輸出 | **有**：`OTEL_LOG_RAW_API_BODIES` | **沒有查到** |
| 請求「預覽」 | 無對應指令 | `codex debug prompt-input`（實驗性） |
| 預覽與真實是否一致 | —— | **已知有落差**（缺基底指示、換行、旗標）（第三方） |
| system prompt | OTel `system_prompt` 事件（條件有出入）；或 raw bodies | 預覽缺 `base_instructions` |
| 結構化事件 | OTel 事件、追蹤（beta） | `[otel]`（搜尋摘要） |
| 提示內容預設 | 遮蔽，要開旗標 | 遮蔽，要設 `log_user_prompt` |
| 設定可放在哪 | shell、使用者與受管設定；**專案設定會被忽略** | `~/.codex/config.toml`；有來源說專案內的不行 |
| 逐字稿與 session | 逐字稿 `.jsonl`（resume 用） | session 檔（在 `CODEX_HOME`） |
| debug log | `--debug-file`；是否含請求本體未明載 | `RUST_LOG`；是否含請求本體未明載 |
| 遮蔽 | extended thinking 內容在 raw bodies 裡被遮蔽 | 工具結果可能仍被匯出（單一來源） |
| 官方頁面的可信度（本文） | 四頁有開啟，部分是摘要 | **沒有開啟任何官方頁面** |

---

## 5. 怎麼選與搭配

![圖：我要看什麼：只想看用量用 /context 或 /status；看 system prompt 用 OTel system_prompt 事件或 raw bodies；看完整請求用 OTEL_LOG_RAW_API_BODIES，Codex 沒有內建要用 proxy；回放 session 用逐字稿或 session 檔；查載入問題用 debug-file；預覽 Codex 的 input 用 debug prompt-input；兩者都要看用 logging proxy；含機密的環境要先決定保存位置與期限](figures/context-debug-choose.svg)

### 5.1 先問三個問題（【建議】）

| 問題 | 傾向 |
|---|---|
| 要看的是「用量與分類」，還是「原文」？ | 用量 → `/context`、`/status`；原文 → 第三層以上 |
| 要看的是「工具產生的紀錄」，還是「實際送出的 bytes」？ | 紀錄 → OTel、預覽；實際 bytes → logging proxy |
| 這個環境能不能留下含程式碼與機密的紀錄？ | 不行 → 不要開 raw bodies；先決定保存位置與期限（第 6 節） |

### 5.2 logging proxy：兩者共通的做法（【建議】，沒有實測）

做法：讓工具把 API 請求送到你控制的代理，代理記錄後再轉給原本的 API。

- **Claude Code**：用 `ANTHROPIC_BASE_URL` 指向代理（第 2.5 節）。代理必須能轉發 Anthropic Messages API 的請求格式與串流；**官方 monitoring 頁面沒有把這當作檢視做法**，提到的只有 traceparent 與串流計量的行為。
- **Codex**：要改模型供應商的 base URL 設定；**我沒有查到具體的設定鍵，標為【未驗證】**。【本庫】[CodeX-CLI](CodeX-CLI.md) 列了 `CODEX_CA_CERTIFICATE`（自訂 PEM CA bundle）與 `SSL_CERT_FILE`（備援），**代理若做 TLS 攔截，要讓工具信任它的 CA**。
- **代理軟體**：搜尋摘要提到 LiteLLM 的 `--detailed_debug` 會印請求本文（相關 PR 說明它曾在幾乎每一步重複印出完整請求本體，之後修正；【第三方】）。我沒有試過任何代理。
- **好處**：看到的就是實際送出的內容，不依賴工具自己產生的紀錄，兩個工具都適用。
- **代價**：額外的元件要維護；代理會看到你的程式碼、機密與（OAuth 登入時的）憑證，必須自己保管；導向後可能影響某些功能（例如 Claude Code 在非官方主機時會停用 Remote Control，第 2.5 節）。

### 5.3 一個小流程（【建議】）

1. 先用 `/context` 或 `/status` 看是不是某一類占太多，多數「為什麼 context 這麼大」的問題到這裡就夠了。
2. 要看 Claude Code 實際送出什麼，在**隔離的測試環境**用 `OTEL_LOG_RAW_API_BODIES=file:<目錄>`，目錄設在受保護的位置，用完刪除。
3. 要看 Codex 或要看真正的 bytes，用 logging proxy；先用不含機密的測試專案。
4. 把結果與第 2.1 節的 `/context` 對照：兩者不一致時，以請求本體為準。

### 5.4 很多人、很多專案、各自放 skill 與 markdown：最後的 context 是什麼（【建議】，沒有實測）

![圖：多人多專案時一次請求的 context 由多個來源合成：企業層與個人層、專案層、子目錄與 add-dir、plugin 與 MCP 與 auto memory；合成後有 system prompt、各層 CLAUDE.md 與 rules、skill 描述、MCP 工具名稱、auto memory 索引、對話與被叫用的 skill 本文；要注意預算競爭、同名遮蔽、每個 session 不同；確定要抓原文，估計用 /context all，基準用 --safe-mode 對照](figures/context-debug-sources.svg)

**核心：最後送出什麼，由「這一次 session」決定，不是由 repo 決定。** 同一個專案，不同的人、不同的工作目錄、不同的 plugin，組合都不一樣；所以公司層級能回答的是「有哪些來源會進來、怎麼競爭」，**每一次實際送出什麼，要抓那次的請求原文**。

【官方】依 context-window 頁面（完整讀到）與 skills 頁面（前段逐字，其餘為摘要）整理：

| 來源 | 什麼時候進 context | 與「很多人放東西」的關係 |
|---|---|---|
| **各層 CLAUDE.md** | 啟動；往上疊加（頁面：AGENTS.md 可取代 CLAUDE.md） | 每個負責人加的都會疊上去，沒有互相取代（【本庫】[Claude-Context](Claude-Context.md) §六） |
| **子目錄 CLAUDE.md 與有 `paths:` 的 rules** | 讀到相關檔案時才載入；壓縮後被摘要掉 | 同一專案裡，不同子目錄的負責人，只在碰到他的檔案時才出現 |
| **skill 描述** | 啟動；**所有 skill 共用約 1% 的 context 視窗**，最少用的先被截掉；單一項目的 `description` 加 `when_to_use` 截在 1,536 字元（摘要） | **多人放越多，越容易有人的描述沒進去**，現象是「寫了卻沒被觸發」 |
| **skill 本文** | 被叫用時；壓縮後每個保留前 5,000 token，合計 25,000（與本庫一致） | 大量使用的 skill 會在長對話裡擠掉彼此 |
| **子目錄的 `.claude/skills`** | 第一次讀或改該子目錄的檔案時，或 `/add-dir` 時（v2.1.257 以上，摘要） | 各專案負責人的 skill 不是一開始就都在 |
| **個人層、企業層、plugin、`--add-dir`** | 啟動；`--add-dir` 會載入該目錄的 skills、commands 與 agents（摘要） | 每個人的個人 skill 與裝的 plugin 都不同，同一個專案在不同人身上結果不同 |
| **同名** | 企業層優先於個人層、個人層優先於專案層；skill 優先於同名 command；plugin 的 skill 帶命名空間可並存（官方表，摘要） | 兩個負責人取了同名，**其中一個不會出現** |
| **auto memory 索引、MCP 工具名稱** | 啟動 | 各人本機不同 |

【建議】三步查法，由輕到重：

1. **看誰最大**：在出問題的同一個工作目錄、同一個使用者身分，用 `/context all`（全螢幕模式）看各類別與逐檔的用量；官方頁面說 `/context` 列出載入了哪些 CLAUDE.md 與 auto memory 檔案。
2. **做基準對照**：用 `--safe-mode`（停用所有自訂內容，含 CLAUDE.md、skills、plugins、hooks、MCP；【本庫】[Claude-Code-CLI](Claude-Code-CLI.md)）啟動，與正常模式比 `/context`；差額就是「自訂內容」的總成本。
3. **要確定，抓原文**：用第 2.4 節的 `OTEL_LOG_RAW_API_BODIES=file:<目錄>`，在請求本體裡找 system prompt、各層 CLAUDE.md 的內容、skill 清單與 MCP 工具定義，確認哪些真的送出、哪些被截掉。**要在同樣的工作目錄與使用者條件下重現。**

【建議】多負責人的約定，降低互相擠壓：

- **description 只寫「何時用」，控制長度**：描述是共用預算，不是文件；細節放本文或附帶檔。
- **少用或有副作用的 skill 設 `disable-model-invocation: true`**：描述不進 context（[AI-Agent](AI-Agent.md) 第 60.2 節）。
- **取名加前綴或做成 plugin**：plugin 的 skill 帶命名空間，不會互相遮蔽；避免與別人、與內建指令同名。
- **CLAUDE.md 只放永遠要遵守的**：大量參考資料放 skill 的附帶檔，不放常駐檔案（[AI-Agent](AI-Agent.md) 第 44 到 48 節）。
- **定期盤點**：數量、描述長度、同名；負責人離職或專案封存時清掉。

**我沒有查到、也沒有驗證的**（【未驗證】）：
- `/context` 是否標出「描述被截掉的 skill」；我沒有找到官方說明，所以第三步要看原文才確定。
- 請求本體裡的 skill 清單是否含檔案路徑；我推測只有名稱與描述（【推論】，沒有看過原文），要對應到負責人，得另外盤點檔案路徑與名稱。**本文沒有提供盤點工具**；這是你之前選擇「只要文件」的範圍。

---

## 6. 隱私與風險

| 風險 | 說明 | 對策（【建議】） |
|---|---|---|
| **raw bodies 含整段對話** | 【官方】「Bodies can include the entire conversation history」：system prompt、每一輪使用者與助理訊息、工具結果 | 只在隔離環境開；`file:` 目錄設嚴格權限；保存期限寫明 |
| **開一個旗標等於同意全部** | 【官方】啟用 raw bodies 等於同意其他三個內容旗標所揭露的一切 | 只開需要的；不要把它常駐在共享環境 |
| **機密進了 log** | 對話裡貼過的 token、金鑰、客戶資料會出現在 bodies 或 proxy log（【推論】） | 收集端做遮蔽；不要送到不受控的後端 |
| **Codex 工具結果仍被匯出** | 【第三方】單一來源：即使不記提示，工具結果可能含檔案內容 | 在收集端遮蔽；先小範圍確認 |
| **子行程沒有繼承 OTEL 變數** | 【官方】Bash、hook、MCP server 不會繼承 `OTEL_*` | 不要期待它們的內部細節出現在同一份遙測裡 |
| **設定放錯地方被忽略** | 【官方】專案與 local settings 不能開遙測與內容旗標 | 放在 shell、使用者設定或受管設定 |
| **以為預覽等於實際送出** | Codex 的預覽有已知落差（第三方）；`/context` 是分類與示意數字 | 重要判斷以請求本體或 proxy 為準 |
| **log 被當成稽核證據** | 事件是工具自己產生的，不是獨立的紀錄（【推論】） | 需要稽核時用獨立的 proxy 或受管設定 |
| **proxy 本身是新的攻擊面** | 代理會看到所有流量與憑證（【推論】） | 只在本機或受控網路；限制存取；用完關閉 |

---

## 7. 常見誤解（【整理】）

| 誤解 | 實際 |
|---|---|
| 「`/context` 顯示的就是送出去的內容」 | 它是分類用量與優化建議，官方頁面沒有說它與實際請求逐位元一致 |
| 「開 `--debug` 就能看到完整請求」 | 官方頁面沒有說 debug 或 verbose 會印出請求本體；官方載明的是 `OTEL_LOG_RAW_API_BODIES` |
| 「逐字稿就是送給模型的 context」 | 逐字稿是用來 resume 的對話記錄；是否含 system prompt 與工具定義，本庫沒有說（我推測不含） |
| 「`codex debug prompt-input` 等於實際送出的 prompt」 | 實驗性預覽；已知缺 `base_instructions`，也可能與真實回合不同（第三方） |
| 「把設定寫在專案的 `.claude/settings.json` 就能開」 | 專案與 local settings 不能開遙測、指定目的地或擷取內容 |
| 「OTel 的內容會送到 Anthropic」 | 目的地是你設定的收集端；回報給 Anthropic 的使用指標是另一套，且不含程式碼與提示詞（本庫） |
| 「extended thinking 也能看到」 | 在 raw bodies 裡會被遮蔽（摘要） |
| 「看過 log 就代表模型只看到這些」 | 模型看到的是請求本體；log 是工具的紀錄，兩者可能不同 |

---

## 8. 與本庫其他文件的關係

| 文件 | 關係 |
|---|---|
| [Claude-Context](Claude-Context.md) | §二 context 怎麼組成（system prompt、專案 context、對話）、§三 逐字稿位置、§七 遙測與資料保存；本文是「怎麼看到實際內容」 |
| [Claude-Code-CLI](Claude-Code-CLI.md) | `--debug`、`--debug-file`、`--verbose`、`--system-prompt-snapshot`、`stream-json` 等旗標；`/context` 指令 |
| [CodeX-CLI](CodeX-CLI.md) | §十三 `codex debug`、`codex exec --json`、`--ephemeral`、`CODEX_HOME`、`RUST_LOG`、自訂 CA 變數 |
| [CodeX-Agent](CodeX-Agent.md) | Codex 的追蹤入口（`/status`、`codex exec` 的 log） |
| [AI-Agent](AI-Agent.md) | 第 16 節記憶與注入風險：log 與 bodies 裡的內容也可能含注入；第 14 節記憶管理 |

---

## 9. 驗證說明與限制

- **沒有實測。** 我沒有執行過 `OTEL_LOG_RAW_API_BODIES`、任何 OTel 匯出、`codex debug prompt-input` 或 logging proxy；第 2.4 節的設定是依文件拼成的示意，第 5 節的做法是設計建議。
- **Claude Code 官方頁面有開啟，但不全是逐字**：
  - monitoring-usage：前段與後段逐字，中段（約 10 萬字元）與最後一小段只讀到抓取工具的摘要。
  - cli-reference：前 39,942 字元逐字（共 53,015），其餘是摘要。
  - env-vars：前 39,947 字元逐字（共 196,457），**最後約 56,510 字元沒有讀**；`OTEL_LOG_RAW_API_BODIES` 在讀到的部分沒有出現。
  - context-window：完整讀到。
- **第 5.4 節的三步查法與多負責人約定是我的建議，沒有實測**；預算（約 1%）、1,536 字元上限、子目錄 skill 的載入時機與同名優先序取自 skills 頁面的**摘要部分**，不是逐字。`--safe-mode` 取自本庫的旗標表。我沒有核對 `/context` 是否標示被截掉的 skill，也沒有看過請求本體裡的 skill 清單實際長什麼樣。
- **未找到的**：`--debug` 的類別清單；debug 與 verbose 是否含請求本體；`api_request` 與 `system_prompt` 事件的欄位表；`--system-prompt-snapshot` 記錄的位置；逐字稿是否含 system prompt 與工具定義。
- **互相矛盾、沒有解決的**：system prompt 事件需要哪些追蹤開關（第 2.4 節）；官方文件之間對 `OTEL_LOG_RAW_API_BODIES` 的涵蓋不一致。
- **Codex 部分沒有開啟任何官方頁面**（`developers.openai.com` 連不上）；`codex debug` 的描述來自本庫與搜尋摘要；已知落差來自 GitHub issue 與回報的標題與摘要，我沒有開啟 issue 全文，**也沒有確認它們在目前版本是否仍成立**；`[otel]` 的說法多來自廠商與部落格頁面。需要驗證時，請把 `developers.openai.com` 加進環境的網路允許清單後再查。
- **`codex.api_request` 的欄位、Codex 的 base URL 設定鍵、代理對 Anthropic 與 OpenAI API 的相容性** 都沒有查到，標為【未驗證】。
- **第三方資料只讀到搜尋摘要**，多為 GitHub issue、部落格與廠商整合頁，彼此可能不一致；我只用在標明的地方。
- **「事件是工具自己產生的，不是獨立紀錄」「代理是新的攻擊面」「OTel 目的地由你設定」是我的類推**。
- **不涵蓋**：OTel 後端的建置、Claude Agent SDK 的 observability（官方另有頁面）、OpenAI API 的 platform logs、雲端供應商（Bedrock、Vertex、Foundry）上的差異。

---

## 10. 參考

**【官方】Claude Code（本次有開啟，部分為摘要）**

- [Monitoring（Claude Code Docs）](https://code.claude.com/docs/en/monitoring-usage)
- [CLI reference（Claude Code Docs）](https://code.claude.com/docs/en/cli-reference)
- [Environment variables（Claude Code Docs）](https://code.claude.com/docs/en/env-vars)
- [Explore the context window（Claude Code Docs）](https://code.claude.com/docs/en/context-window)

**【官方】Codex（只讀到搜尋結果摘要，沒有開啟）**

- [Developer commands / CLI reference（OpenAI Developers）](https://developers.openai.com/codex/cli/reference)

**【第三方】（搜尋結果摘要，沒有開啟全文）**

- [OTEL_LOG_RAW_API_BODIES 文件缺漏（anthropics/claude-code issue #49310）](https://github.com/anthropics/claude-code/issues/49310)
- [debug prompt-input 與 codex exec 的換行差異（openai/codex issue #61038）](https://github.com/openai/codex/issues/61038)
- [Codex API 活動記錄（openai/codex issue #10795）](https://github.com/openai/codex/issues/10795)
- [Codex OpenTelemetry 監控（futureagi）](https://futureagi.com/blog/codex-opentelemetry-monitoring/)
- [Codex CLI OpenTelemetry（Daniel Vaughan）](https://codex.danielvaughan.com/2026/03/28/codex-cli-opentelemetry-observability/)
- [Codex CLI 整合（Coralogix）](https://coralogix.com/docs/integrations/ai-observability/codex-cli/index.md)

**【本庫】**

- [Claude-Context](Claude-Context.md)、[Claude-Code-CLI](Claude-Code-CLI.md)、[CodeX-CLI](CodeX-CLI.md)、[CodeX-Agent](CodeX-Agent.md)、[AI-Agent](AI-Agent.md)
