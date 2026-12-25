# 前線部署工程師（FDE）：做什麼、需要哪些技能、怎麼練

> 資料日期：2026-12-25  
> 範圍：FDE（Forward Deployed Engineer）的工作內容、與相近角色的差別、需要的技能、練習方法，以及小公司怎麼用這個角色。  
> 讀法：**🔎** 取自職缺、媒體與部落格的搜尋摘要，**我沒有開啟原文**；**【建議】** 是我的歸納與判斷，沒有實測。多數來源是招聘、培訓或廠商網站，偏向宣傳這個角色，看的時候要打折。

## 先看結論

- **FDE 是進到客戶現場，把產品做進實際流程並負責上線的工程師**；重點是寫正式環境的程式，不只是展示或給建議。
- **先是合格的軟體工程師，再是會面對客戶的人**：雇主看的是能交付正式系統的經驗，AI 技能加在上面。
- **拉開差距的是找對問題、溝通與評估**（【建議】）。
- **小公司不必請廠商派 FDE**：指定一位內部工程師，用兩週做出一個真的有人用的小工具，比較實際（【建議】）。

---

## 1. FDE 是什麼

- 起源於 Palantir，內部稱為 Delta；起始時間各來源不一，從約 2006 年到 2010 年代初都有。據稱到 2016 年左右，Palantir 的 FDE 比一般軟體工程師還多 🔎。
- 現在 AI 公司也在招：OpenAI、Anthropic、Scale AI 都有職缺 🔎。
- 台灣：和碩、鴻海、緯創有「Edge AI 前線部署工程師」職缺，工作包含把視覺與語言模型部署到現場、串接 MES 與 ERP；和泰汽車、Dcard 也在找 🔎。
- 為什麼需要：買了模型不等於能用，難的是接資料、接系統、處理權限、確認答案準不準、讓員工真的使用（【建議】）。

| 角色 | 主要工作 | 寫正式環境的程式嗎 |
|---|---|---|
| **FDE** | 在客戶現場找問題、實作、上線，並負責後續 | **會** 🔎 |
| 解決方案架構師 | 規劃架構、評估選項、指導導入，交付設計 | 較少 🔎 |
| 一般軟體工程師 | 開發給所有客戶用的產品 | 會，但較少直接面對客戶 |
| 顧問 | 分析與建議 | 通常不會 |

各公司的定義不一致，看職缺要看工作內容，不要只看職稱。FDE 在資安文件裡也可能指全磁碟加密（Full Disk Encryption）。

---

## 2. 需要的技能

![圖：FDE 的工作循環：找對問題、兩週做出第一版、量準不準、能長期使用，再看實際使用結果；每一步對應用到的技能](figures/fde-skills-loop.svg)

| 類別 | 要會什麼 | 重要性 |
|---|---|---|
| **軟體工程** | Python（常見再加 JavaScript／TypeScript）、SQL、API 串接、雲端、測試、除錯別人的舊系統 | 必備 🔎 |
| **找對問題** | 訪談使用者、看實際流程、排優先順序、敢說「這個不該用 AI」 | 必備 |
| **溝通** | 向營運主管解釋技術限制，也聽懂對方的業務限制 | 必備 🔎 |
| **AI 應用** | LLM 應用、RAG、agent、工具呼叫與 MCP、選模型、控制成本 | AI 相關職缺常見要求 🔎 |
| **評估** | 建測試題、量準確率、分析錯在哪裡 | 【建議】必備，容易被忽略 |
| **部署與資安** | 雲端與容器、登入整合（SSO）、權限、日誌、合規要求 | 重要 🔎 |
| **產業知識** | 客戶的行話、流程與系統，例如製造業的 MES | 加分，可以邊做邊學 |

不太需要：自己訓練大模型、深入的數學理論（【建議】）。

---

## 3. 職缺實際要求什麼（🔎）

| 來源 | 要求 |
|---|---|
| OpenAI（政府部門 FDE） | 5 年以上工程或技術部署經驗、Python 或 JavaScript 等全端能力、出差最多 50%、需要美國安全許可 |
| Anthropic（Applied AI 團隊，二手轉述） | 4 年以上面對客戶的技術工作經驗、很強的 Python、正式環境的 LLM 經驗 |
| 招聘指南 | 第一份 FDE 工作前，通常有 2 到 5 年交付正式軟體的經驗 |
| 台灣媒體整理 | 多數公開職缺要求 5 到 8 年產品級工程經驗、雲端實戰與 LLM 應用經驗 |

- **這通常不是新鮮人的職位**。有培訓機構說會 Python 與串 API 就能入門，和上面職缺的要求差距很大。
- 溝通與協調估計佔三到四成的時間。
- 薪資各來源差異很大，沒有權威數據，這裡不列。

---

## 4. 怎麼練（【建議】）

1. **選一個身邊的真實問題**，例如同事每天花一小時查文件。
2. **兩週內做出第一版**，讓 3 到 5 個人真的用。
3. **準備約 30 題測試**，量準確率，找出錯誤原因再改。
4. **加上權限、日誌、成本上限**，變成可以長期使用的服務。
5. **寫一頁成果**：原本花多久、現在花多久、還有什麼做不到。

| 要練的技能 | 本庫材料 |
|---|---|
| 部署、權限、文件檢索 | [Enterprise-Plugin-Deployment](Enterprise-Plugin-Deployment.md)、[examples/large-scale-knowledge](../examples/large-scale-knowledge/README.md) |
| 企業整合與流程 | [Enterprise-AI-Integration](Enterprise-AI-Integration.md) |
| 從驗證到上線、評測 | [Claude-Coredump-MVP](Claude-Coredump-MVP.md) |
| 串接外部系統的程式 | [Claude-Coredump-Code](Claude-Coredump-Code.md) |
| agent 與工具的概念 | [AI-Agent](AI-Agent.md) |

---

## 5. 小公司怎麼用這個角色（【建議】）

- **指定一位內部工程師**，給固定時間，讓他坐到使用者旁邊。
- **一次只做一個問題**，做完看有沒有人持續使用，再決定下一個。
- **選人先看工程與溝通**，AI 工具可以學；面試請對方說明一個「做完真的有人用」的系統，以及做錯過什麼。
- **先講清楚權限**：能接哪些系統、哪些資料不能送到外部模型。
- 常見的失敗：一開始就買平台、只做展示沒有人用、沒有測試就上線、只有一個人懂而沒有文件。

---

## 6. 驗證說明與限制

- 全部來自搜尋摘要與我的歸納，沒有開啟原文，也沒有訪談過 FDE。
- Anthropic 的要求是第三方轉述；OpenAI 只看到政府部門的職缺，不代表其他 FDE 職缺。
- 台灣職缺數量、薪資與經驗要求沒有官方統計，請直接查 104 與各公司的職缺頁。
- 第 4、5 節的週數、人數與題數是建議值，不是業界標準。

---

## 7. 參考（🔎，只讀到搜尋摘要）

- 角色與起源：[Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)、[Wikipedia](https://en.wikipedia.org/wiki/Forward_Deployed_Engineer)、[FDE 與解決方案架構師](https://kanerika.com/blogs/forward-deployed-engineer-vs-solutions-architect/)。
- 職缺：[OpenAI FDE, Gov](https://openai.com/careers/forward-deployed-engineer-gov-washington-dc/)、[Scale AI FDE, GenAI](https://scale.com/careers/4593571005)、[職缺彙整](https://explainx.ai/blog/forward-deployed-engineer-jobs-titles-employers-how-to-apply-2026)、[招聘指南](https://fde.academy/blog/hire-forward-deployed-engineers-guide)。
- 台灣：[104 職場力](https://blog.104.com.tw/forward-deployed-engineer-fde-ai-jobs/)、[天下雜誌](https://www.cw.com.tw/article/5142664)、[遠見](https://www.gvm.com.tw/article/131491)、[CIO Taiwan](https://www.cio.com.tw/114052/)、[FDE 和 FAE 差在哪](https://blog.guavamax.com/posts/fde-vs-fae-taiwan/)。
