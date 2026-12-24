# 企業如何架 Claude Code plugin：marketplace、managed settings 與 MCP server

> 資料日期：2026-12-20；第 6.1、6.2 節為 2026-12-21；第 6.3 節為 2026-12-23  
> 範圍：企業內部發佈與強制啟用 Claude Code plugin 需要哪些元件、要不要架伺服器、部署步驟、依部門啟用、鎖定與管控、何時需要自己的 MCP server（含內部統一控管的技術文件，第 6.1 節；技術文件很多時怎麼找到相關資料，第 6.2 節；過濾、RAG 與 wiki，第 6.3 節），以及沒有網域名稱時用 IP 或內部 DNS（第 9 節）。  
> 依據：本庫〈[Claude-Plugin-Internal](Claude-Plugin-Internal.md)〉（官方文件 2026-11-11 讀取）、〈[Claude-Code-Skills](Claude-Code-Skills.md)〉第 12 節、〈[Enterprise-AI-Integration](Enterprise-AI-Integration.md)〉第 6.10 到 6.12 節；這份是把三份的部署相關內容集中整理，沒有新查官方頁面。  
> 第 9 節（用 IP 內部部署）是另外查的：只讀到官方頁面的搜尋摘要，沒有開啟完整頁面。  
> 標記：✅ 官方文件明載（取自上述本庫文件）　🔎 官方頁面的搜尋摘要，沒有開啟完整頁面　🛠 建議做法，非官方流程　⚠️ 未驗證，或來自社群回報

## 1. 先給答案

- **plugin 本身不用架伺服器** ✅：marketplace 是一個含 `.claude-plugin/marketplace.json` 的 git repo，放在公司現有的 GitHub 或 GitLab 即可，可以是私有 repo。
- **派發與強制啟用用 managed settings** ✅：`extraKnownMarketplaces` 加 `enabledPlugins`，沿用公司既有的派發管道。
- **真正要部署成服務的，只有 plugin 帶的 MCP server**：plugin 要查內部系統或大量文件時才需要；多人共用建議部署成遠端 HTTP server，加統一認證 🛠。
- **內部統一控管的技術文件，不一定要 MCP** 🛠：內容與更新控管靠 git repo 加 CI 同步就夠；有權限差異、要稽核、有 claude.ai 使用者要查，才加唯讀的檢索 MCP（第 6.1 節）。
- **技術文件很多時，找得到靠文件整理，再靠搜尋** 🛠：先補好檔名、frontmatter、摘要與別名；用 `Grep` 加索引起步；命中率不夠再加檢索服務；用 30 到 50 個真實問題量測（第 6.2 節）。
- **MCP 後面可以同時接 RAG 與 wiki** 🛠：先查審核過的 wiki，沒有再查原始文件的 RAG；過濾寫在 server 裡，權限依登入身分強制（第 6.3 節）。
- **沒有網域名稱也可以** 🔎：Claude Code 從使用者電腦直接連內部的 git 與 MCP server，可以用 IP；用 HTTPS 時要讓 Claude Code 信任內部 CA，建議另設內部 DNS 名稱（第 9 節）。

## 2. 架構元件

![圖：企業部署 plugin 的架構：plugin 修改以 PR 提交、CI 驗證、合併進放在公司 git host 的 marketplace repo，不用架伺服器；IT 依群組發佈 managed settings，使用者機器的 Claude Code 自動註冊並用自己的 git 認證 clone；選用的遠端 MCP server 依登入身分過濾、唯讀並記錄稽核，再查內部系統或文件索引](figures/enterprise-plugin-deploy-arch.svg)

| 元件 | 是什麼 | 要不要架伺服器 |
|---|---|---|
| **marketplace** | 含 `.claude-plugin/marketplace.json` 的 git repo ✅ | 不用，放在公司現有的 git host |
| **plugin** | marketplace repo 裡的資料夾，或各自的 repo ✅ | 不用 |
| **派發與強制啟用** | managed settings：`extraKnownMarketplaces` 加 `enabledPlugins` ✅ | 不用新伺服器，沿用既有派發管道 |
| **MCP server**（選用） | 查內部系統或大量文件 | **要**；多人共用建議遠端 HTTP 加統一認證 🛠 |
| **CI**（建議） | 跑 `claude plugin validate`、測試、文件同步 🛠 | 用公司現有的 CI |

使用者端安裝 plugin 時，是在自己的機器上用自己已存的 git 認證 clone ✅，所以私有 repo 要讓每個使用者都有讀取權限。

## 3. 部署步驟（建議順序）🛠

1. **建 marketplace repo**：例如 `your-org/acme-marketplace`，先放 1 到 2 個 plugin。名稱要選別人不太會用的，因為使用者不能有兩個同名的 marketplace ✅。條目的 `name` 要和 plugin 的 `plugin.json` 一致 ✅。
2. **在 CI 驗證**：每次 PR 對整個 marketplace 和每個 plugin 跑格式檢查。
3. **發佈 managed settings**：由 IT 發到每台機器，讓 marketplace 自動註冊、plugin 自動安裝並啟用（第 4 節）。
4. **依部門啟用**：把不同的 managed settings 分別發給各群組（第 5 節）。
5. **需要時才架 MCP server**：遠端 HTTP、角色取自登入身分、先只做唯讀工具（第 6 節）。
6. **最後才鎖定來源**：等前面都穩定再開，否則現有的專案 skill 會失效（第 7 節）。

CI 的格式檢查指令：

```bash
claude plugin validate ./acme-marketplace --strict
```

## 4. managed settings 範例 ✅

```json
{
  "extraKnownMarketplaces": {
    "acme-marketplace": {
      "source": { "source": "github", "repo": "your-org/acme-marketplace" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "acme-core@acme-marketplace": true
  }
}
```

- 使用者在自己的設定裡停用也擋不住，managed 優先 ✅。
- managed settings 依 server-managed、MDM、設定檔的順序檢查，**只有一個來源生效**；要合併多個來源，設 `managedSourcesBehavior: "merge"` ✅。
- 只針對**單一 repo**：在該 repo 的 `.claude/settings.json` 設同樣兩個鍵，但 `enabledPlugins` **不會自動安裝**，每位貢獻者還要自己安裝 ✅：

```bash
claude plugin install acme-core@acme-marketplace --scope project
```

## 5. 依部門啟用

- **官方沒有「依使用者或部門」的單一開關** ✅：所有 plugin 相關設定都套用到收到設定的每個人。
- 做法：把不同的 managed settings 分別發給各群組，例如全員一份（只啟用 `acme-core`）、計費團隊一份（`acme-core` 加 `acme-billing`）。
- 拆 plugin 的方式 🛠：共同的 `acme-core`（導航、通用規範）加每個領域一個 plugin；不要把所有領域放進同一個 plugin 再全員啟用，否則每個人都會背著全部的 skill 描述。

範例檔見本庫 [`examples/large-scale-knowledge/managed-settings/`](../examples/large-scale-knowledge/managed-settings/)。

## 6. 什麼時候需要自己的 MCP server

| 需要 | 不需要 |
|---|---|
| 要**依使用者身分過濾**（權限只能在服務端做） | 文件放在 git repo，而且大家都能看全部：clone 下來用 `Read`、`Grep` |
| **多個 AI 應用要共用**同一份知識 | 只是流程、規定、檢查清單：skill、`CLAUDE.md`、rules |
| **claude.ai 或 Cowork 使用者**也要查（他們讀不到本機檔案） | 已有好用的內部 CLI：直接用 `Bash`，官方 costs 頁面說這比 MCP 更省 context ✅ |
| 量大到檔名與 `grep` 找不到，需要排序或語意搜尋 | 已有現成的 MCP server：先評估，不要重做 |
| 常改、要稽核誰查了什麼 | 只想分發 skill 與 markdown：git、plugin、內部 marketplace |

架的話 🛠：

- **部署成遠端 HTTP**：一處部署、一處維護；本機 stdio server 在 claude.ai 不能用 ✅。
- **角色取自登入身分**（SSO、OAuth），不是讓使用者自己填。
- **先做唯讀**：工具少而精（例如 `search`、`get_doc`、`list_domains`），輸出有數量與長度上限。
- **MCP 只是介面**：搜尋品質取決於後面的索引；不要讓模型一份一份讀大量文件。
- **間接注入** ✅：工具結果會進 context，文件內容可能夾帶惡意指示，要控管來源。

plugin 的 `.mcp.json` 連遠端 server，token 用 `userConfig` 的 `sensitive` 欄位收 ✅：

```json
{
  "mcpServers": {
    "kb": {
      "type": "http",
      "url": "${user_config.kb_url}",
      "headers": { "Authorization": "Bearer ${user_config.kb_token}" }
    }
  }
}
```

### 6.1 內部統一控管的技術文件：要不要 MCP 🛠

先分清楚「控管」指哪一種；多數情況先不用 MCP，等有需要再加。

| 「控管」的意思 | git repo 加 plugin 夠嗎 | 要不要 MCP |
|---|---|---|
| **內容控管**：一份來源、有 owner、要審查、有版本、能追蹤誰改了什麼 | 夠：文件放一個 git repo，用 PR 審查，CODEOWNERS 指定負責人（CODEOWNERS 是 GitHub 的功能，不是 Claude Code 的） | 不用 |
| **更新控管**：改了之後所有人都拿到最新版 | 大致夠：CI 把文件同步進 plugin，managed settings 設 `autoUpdate` 派發；但使用者要等 plugin 更新 | 要即時生效才需要 |
| **存取控管**：不同的人看到不同的文件，例如財務文件只有財務能看 | 不夠：clone 下來的人看得到全部 | **要**，在服務端依登入身分過濾 |
| **稽核控管**：要記錄誰查了哪份文件 | 不夠 | **要**，集中在服務端記錄 |

**建議的做法：先不架，等有需要再加**

1. **文件 repo 當唯一來源**：每份文件加 frontmatter，標明 owner、更新日期、適用範圍。
2. **依功能分類**：必須遵守的規定放 managed `CLAUDE.md` 或專案 rules ✅（plugin 根目錄的 `CLAUDE.md` 不會載入）；常用的少數參考資料由 CI 同步進對應 skill 的 `references/`；其餘技術文件留在 repo，讓 Claude 用 `Read` 與 `Grep` 查。
3. **出現下列任一項再加唯讀的檢索 MCP**：文件有權限差異；有 claude.ai 或 Cowork 使用者要查（他們讀不到本機檔案）；量大到 `grep` 找不到或找不準，需要排序或語意搜尋；文件常改、不想每次重發 plugin；要稽核誰查了什麼。

**架的話，針對技術文件再加幾點**：

- **回傳附出處**：文件 id、更新日期、owner，讓使用者能回頭查證。
- **控管誰能寫入文件**：技術文件可能夾帶指令式文字，是間接注入的來源之一。
- **權限在服務端做**，角色取自登入身分；使用者自己填的角色不是安全邊界。

可執行的縮小版範例見 [examples/large-scale-knowledge](../examples/large-scale-knowledge/README.md)：文件 repo 加 frontmatter、路由腳本把 `reference` 同步進 skill、`corpus` 交給唯讀檢索 MCP 並依 audience 過濾。

### 6.2 技術文件很多時，怎麼有效率找到相關的資料 🛠

**找得到，七成靠文件本身整理得好，三成靠搜尋工具。** 這一節是建議，整理自本庫 [Enterprise-AI-Integration](Enterprise-AI-Integration.md)、[Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md) 與 `examples/large-scale-knowledge`，搜尋品質沒有在實際文件上量測。

**① 先整理文件，最划算**

| 做法 | 為什麼有效 |
|---|---|
| 檔名與標題要具體：`rollback-guide.md` 比 `notes2.md` 好 | `grep`、檔名比對與模型判讀都靠它 |
| 每份文件加 frontmatter：id、標題、領域、類型、owner、更新日期、一句話摘要、關鍵字與別名 | 能依領域與類型縮小範圍，過期的能被找出來 |
| 「什麼時候讀」寫成一句話 | 不開檔就能判斷相不相關 |
| 別名與中英文對照，例如「回復／rollback／回滾」 | 最常見的找不到，是問法和文件用字不同 |
| 一份文件一個主題，太長的拆成主題檔 | 整份讀入是純成本，也讓搜尋結果更準 |
| 每個目錄一份索引（README 或目錄表） | 先讀索引再讀內容，比全庫搜尋快 |
| 刪掉或標記過期文件 | 找到過期的內容比找不到更糟 |

`examples/large-scale-knowledge` 的 `kb_route.py` 可以自動檢查欄位、對過期文件警告，並從 frontmatter 產生導覽表，避免索引過期。

**② 搜尋分三層，由簡到繁**

1. **文件放 git repo，讓 Claude 用 `Grep` 與 `Read` 找**：文件量不大、大家都能看全部時就夠；前提是上面的結構要好。
2. **常用的少數文件掛在 skill 底下**（`references/`），附「什麼時候讀」的表：最常見的任務不用搜尋就拿到。
3. **加檢索服務（MCP 或 RAG）**：量大到 `grep` 找不到、問法與用字差很多，或有權限差異、要稽核、有 claude.ai 使用者要查時再加（第 6.1 節）。

檢索服務的做法：

- **混合搜尋**：關鍵字（BM25）抓精確詞，例如錯誤碼、服務名；向量搜尋抓語意相近的說法。技術文件有很多精確詞，不要只用向量。
- **中文要處理斷詞**：範例用兩字切分（bigram）示範，正式環境要用專門的分詞或搜尋引擎。
- **回傳摘要與出處**（id、更新日期、owner），讓模型先看摘要再決定要不要讀全文，不要一次回傳整份文件。
- **支援依領域、類型縮小範圍**，工具少而精：`search`、`get_doc`、`list_domains`。

**③ 用資料決定，不要憑感覺**

- 準備 30 到 50 個真實問題，每題標出正確答案在哪份文件。
- 量兩個數字：**前 3 筆結果有沒有包含正確文件**，以及**模型最後有沒有引用到它**。
- 每次改結構、換搜尋方法、改摘要就重跑；找不到的題目看原因：用字不同（補別名）、文件太長（拆檔）、文件不存在（補文件）、排序不好（換搜尋方法）。

**④ 常見的坑**

| 坑 | 為什麼不好 |
|---|---|
| 一開始就上向量資料庫 | 文件結構沒整理，向量搜尋只是把混亂搬進索引 |
| 把全部文件塞進 context 或一個大 skill | 成本高，也找不準 |
| 不處理過期內容 | 舊版文件排在前面，Claude 會用錯的資料回答 |
| 只看搜尋結果漂亮 | 要看最後回答有沒有引用到正確文件 |

**建議的順序**：盤點文件並補 frontmatter 與摘要；用 `Grep` 加索引測試，量前 3 筆命中率；常用的掛進 skill；命中率不夠或有權限需求，再加檢索服務。

### 6.3 MCP 可以過濾什麼，後面怎麼接 RAG 與 wiki 🛠

**MCP 只是入口**：負責把查詢送過去、把結果送回來。過濾要寫在你們的 server 裡，RAG 與 wiki 則是入口後面的資料來源，可以同時接。

![圖：Claude 呼叫一個 MCP server，server 依身分過濾權限、限制筆數並標示來源；先查整理審核過的 wiki，沒有再查原始文件的 RAG；常被問到的問題由人審核後寫成 wiki 頁面](figures/enterprise-plugin-rag-wiki.svg)

**① 可以過濾什麼**

| 過濾方式 | 例子 | 由誰決定 |
|---|---|---|
| 相關性 | 只回傳最相關的 5 筆 | server 的搜尋引擎 |
| 範圍 | 只查計費領域、只看某日之後更新的 | Claude 依問題帶參數 |
| **權限** | 財務文件只有財務查得到 | **server 依登入身分強制** |
| 長度 | 先回標題與摘要，要看再取全文 | server 設上限 |
| 段落 | 只回相關的那一節 | server 先把文件切段 |
| 敏感資訊 | 遮掉身分證號、金鑰 | server 回傳前處理 |

- **權限不能靠提示詞**：資料只要送到模型，就可能被說出來。
- **過濾準不準看文件整理**：沒有標領域、日期、可看的對象，server 就沒有依據可以過濾（第 6.2 節）。
- `examples/large-scale-knowledge` 已做到領域、角色、筆數與長度；**沒有做**切段、依日期過濾與遮蔽敏感資訊，角色也只是使用者自填的示範。

**② RAG 與 wiki 的分工**

| | RAG | Wiki |
|---|---|---|
| 內容 | 原始文件，切段後建索引 | 人或 AI 整理過的頁面 |
| 適合 | 量大、問法不固定：規格、手冊、會議紀錄 | 反覆用到的結論：排查經驗、常見問題、決策原因 |
| 優點 | 新文件重建索引就查得到 | 答案完整，已去除重複與矛盾 |
| 缺點 | 只拿到片段，可能找錯段 | 要有人維護與審核，會過期 |

公司的 wiki 如果是 Confluence、Notion 這類現成系統，先看有沒有官方的 MCP server，不要重做。

**③ 合在一起怎麼查**

1. 先查 wiki：有審核過的答案就直接用。
2. 沒有再查 RAG：從原始文件找段落。
3. 回答附出處，並標明來自 wiki 還是原始文件。
4. 常被問到的問題，由人審核後整理成新的 wiki 頁面。

工具不用多：一個 `search` 同時查兩邊並標示來源類型，加一個 `get_doc` 讀全文。

**④ 要注意**

- **兩邊權限要一致**：從機密文件整理出來的 wiki 頁面，也要套用同樣的權限，否則會從 wiki 洩漏。
- **內容衝突要有規則**：例如以原始文件為準，並提醒 wiki 頁面需要更新。
- **AI 整理的頁面要人審核**，否則錯誤會被當成正確答案一直引用。

**建議順序**：文件放 git 用 `Grep` 查 → 把最常被問的 20 到 30 題整理成 wiki 頁面 → 找不準或要控管權限時，再加 MCP 與 RAG。

更完整的分層設計見 [Enterprise-Knowledge-Base](Enterprise-Knowledge-Base.md)，wiki 的可執行範例見 [Claude-Coredump-Wiki](Claude-Coredump-Wiki.md)。

## 7. 鎖定與管控 ✅

| 目的 | 設定 | 注意 |
|---|---|---|
| 只允許公司的 marketplace | `strictKnownMarketplaces`（允許清單）加 `disableSideloadFlags` | 允許清單漏掉 `{ "source": "skills-dir" }`，使用者放在 `.claude/skills/` 的目錄型 plugin 會停止載入 |
| 不准專案或個人另外放 skill | `strictPluginOnlyCustomization`，可只鎖 `["skills"]` | 會讓現有的專案 skill 失效，最後才開 |
| 封鎖特定 plugin | managed `enabledPlugins` 設成 `false` | 所有 scope 都擋，且從 marketplace 列表隱藏 |
| 隱藏某個 skill | `skillOverrides` | **不影響 plugin 的 skill**；plugin 要用 `/plugin` 或 `enabledPlugins: false` |
| 管控 MCP server | `allowedMcpServers`、`deniedMcpServers`、`managedMcpServers` | — |
| 稽核 | OpenTelemetry 的 `plugin_installed`、`plugin_loaded` 事件 | — |

## 8. 平台差異

- 以上是 **Claude Code** 的做法。
- claude.ai 與 Cowork 支援的元件較少 ✅：有 `bin/` 的 plugin 不會安裝；本機 stdio MCP 不能在 claude.ai 使用，要改用遠端 `https://` 網址。
- ⚠️ claude.ai 組織後台怎麼統一派發 plugin，本庫筆記沒有整理，這裡也沒有查證。主要用 claude.ai 的公司，要另外查官方的組織管理文件。

## 9. 沒有網域名稱：用 IP 或內部 DNS

本節依據官方頁面的**搜尋摘要**（標 🔎），我沒有開啟完整頁面，也沒有實際用 IP 測過。

**可以用 IP。** Claude Code 跑在使用者自己的電腦上，是從使用者電腦**直接連**公司內部的 git 與 MCP server；只要內網連得到，不需要公開的網域名稱。

### 9.1 marketplace（git repo）

- marketplace 可以放在任何 git host，包括 GitLab、Bitbucket 與自架的伺服器；使用者電腦要有 `git`，且連得到那台主機 🔎。
- **網址要以 `.git` 結尾** 🔎：Claude Code 靠 `.git` 結尾分辨「git repo」與「直接指向 `marketplace.json` 的網址」（GitHub issue #27526 也回報這個行為）。
- git 本身接受 IP 形式的網址；Claude Code 用 IP 加 `.git` 的寫法我沒有實測 ⚠️。

```bash
claude plugin marketplace add https://10.0.0.20/platform/acme-marketplace.git
```

managed settings 的寫法，官方繁中頁面示範的是 `"source": "url"` 加 `.git` 網址 🔎：

```json
{
  "extraKnownMarketplaces": {
    "acme-marketplace": {
      "source": { "source": "url", "url": "https://10.0.0.20/platform/acme-marketplace.git" }
    }
  }
}
```

另有 `"source": "git"` 類型 🔎，但它在 `extraKnownMarketplaces` 裡的確切欄位名稱沒查到 ⚠️，用之前請對照官方 settings 參考文件。

### 9.2 遠端 MCP server

`.mcp.json` 的 `url` 可以直接寫 IP，例如 `https://10.0.0.30:8443/mcp`。要處理的是憑證：

| 情況 | 要做什麼 |
|---|---|
| HTTPS 加 IP | 憑證由公司內部 CA 簽發，且要包含這個 IP（IP SAN）；這是 TLS 的一般規則，不是 Claude Code 特有的 |
| 讓 Claude Code 信任內部 CA | 設 `NODE_EXTRA_CA_CERTS` 指向公司 CA 的 PEM 檔；連遠端 MCP server（包括登入請求）也會套用 🔎 |
| 較新版本 | 也能讀作業系統的憑證庫：原生安裝版都支援，npm 安裝版需要 Node 22.15 以上 🔎 |
| HTTP 不加密 | 技術上連得通，但 token 會以明文在內網傳送，不建議 🛠；OAuth 登入對 HTTP 有沒有限制沒有查證 ⚠️ |

```bash
export NODE_EXTRA_CA_CERTS=/path/to/company-ca.pem
```

社群回報的坑（⚠️ GitHub issue，未驗證）：寫在 `settings.json` 的 `env` 不一定生效，用 shell 的 export 較可靠；Windows 上有版本不吃這個變數；桌面版不會把這個變數傳給它啟動的 CLI。

### 9.3 建議：用內部 DNS 🛠

不需要買網域，在公司內部 DNS 設內部名稱即可，例如 `git.corp.internal`、`kb.corp.internal`：

- IP 換了只要改 DNS，不用改 managed settings、`.mcp.json`，也不用重發所有 plugin。
- 憑證可以用名稱簽發，比用 IP 好管理。

直接用 IP 也能運作；內部 DNS 是為了之後好維護。

### 9.4 要先確認的兩件事

- **Claude Code 還是要連得到模型服務**：除非改用 Bedrock、Vertex 等雲端供應商，否則要能連到 Anthropic 的 API；內部部署的只有 marketplace 與 MCP，不包括模型。有公司 proxy 要另外設定（官方 corporate proxy 頁面）🔎。
- **claude.ai 與 Cowork 的連線方式不同** ⚠️：我的理解是 claude.ai 的遠端連接器從 Anthropic 的雲端連過去，而不是從使用者電腦，因此連不到內網 IP；這點沒有查證。只用 Claude Code 沒有這個問題。

## 10. 沒有驗證的

- 這份是整理，沒有在企業環境實際部署過；第 4 節的 JSON 格式取自本庫已整理的官方範例，`examples/large-scale-knowledge` 只用 `claude plugin validate` 與本機安裝驗證過 marketplace 與 plugin，managed settings 沒有實際發佈測試。
- `strictKnownMarketplaces` 的細節只讀到索引表的摘要，沒有核對完整頁面 ⚠️。
- `strictPluginOnlyCustomization` 的實際影響要在測試環境先驗證 ⚠️。
- **第 9 節（用 IP）**：只讀到官方頁面的搜尋摘要；沒有實際用 IP 安裝 marketplace 或連 MCP server；`"source": "git"` 的欄位名稱、OAuth 對 HTTP 的限制、claude.ai 連接器從哪裡連線都沒有查證；`NODE_EXTRA_CA_CERTS` 的問題來自社群回報。
- **第 6.1 節**：整理自本庫 Enterprise-AI-Integration §6.10、§6.11 與 `examples/large-scale-knowledge` 的設計，沒有新查官方頁面，也沒有在企業環境實際部署；「先不架 MCP」的判斷是建議，沒有實測 `Read`／`Grep` 在大量文件下找得準不準。
- **第 6.2 節**：整理自本庫的既有筆記與範例加上我的判斷，沒有新查官方頁面，也沒有在你們的文件上量測；「七成靠整理、三成靠搜尋」只是說明優先順序的比喻，不是量測結果；混合搜尋與中文斷詞是一般做法，範例的 BM25 只是示範，沒有評估過真實文件的搜尋品質。
- **第 6.3 節**：設計建議，沒有實測，也沒有新查官方頁面；本庫目前沒有 MCP、RAG、wiki 三者合在一起的可執行範例；Confluence、Notion 是否有官方 MCP server 沒有查證。
- 官方產品功能與設定鍵變動快，上線前請以現行官方文件為準。

## 11. 參考

- 本庫：[Claude-Plugin-Internal](Claude-Plugin-Internal.md)（第三、六、十一節）、[Claude-Code-Skills](Claude-Code-Skills.md)（第 12 節）、[Enterprise-AI-Integration](Enterprise-AI-Integration.md)（第 6.9 到 6.12 節）、[examples/internal-marketplace](../examples/internal-marketplace/README.md)、[examples/large-scale-knowledge](../examples/large-scale-knowledge/README.md)。
- 官方：[Create a marketplace](https://code.claude.com/docs/en/plugins/marketplace-reference.md)、[Manage plugins for your organization](https://code.claude.com/docs/en/plugins/org.md)、[Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference.md)。
- 第 9 節（🔎 只讀到搜尋摘要）：[Host a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace)、[Discover plugins](https://code.claude.com/docs/en/discover-plugins.md)、[Plugin marketplaces（繁中）](https://docs.claude.com/zh-TW/docs/claude-code/plugin-marketplaces)、[Claude Desktop：Plugin marketplaces](https://claude.com/docs/third-party/claude-desktop/plugin-marketplaces.md)、[Network config](https://code.claude.com/docs/en/network-config)、[Corporate proxy](https://code.claude.com/docs/en/corporate-proxy)。
- 第 9 節（⚠️ 社群）：[GitHub issue #27526](https://github.com/anthropics/claude-code/issues/27526)、[#22559](https://github.com/anthropics/claude-code/issues/22559)、[codanna：自簽 HTTPS 的 MCP 設定](https://docs.rs/crate/codanna/0.5.8/source/mcp-https-self-signed.md)。
