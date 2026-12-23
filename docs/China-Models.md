# 中國模型比較：編程、code review、價格與自架

> 資料日期：2026-12-23；匯率 1 美元 ＝ 33.03 台幣（2026-12-21 收盤）  
> 範圍：阿里（千問 Qwen）、DeepSeek、Kimi、智譜 GLM、MiniMax 的編程與 code review 能力、API 與月租價格、自架成本，以及小公司怎麼選。DeepSeek 與 Kimi 的架構細節見 [DeepSeek-Kimi](DeepSeek-Kimi.md)。  
> 讀法：**✅** 官方頁面的搜尋摘要；**🔎** 第三方（比價網站、部落格、排行榜）；**⚠️** 來源矛盾、只有少數來源或沒查到；**【推論】** 我的計算或推估。  
> ⚠️ **全部來自搜尋摘要**：我沒有開啟任何原文，沒有呼叫任何一家的 API，也沒有實測。價格、額度與版本今年改過多次，採用前請看官方頁面。

## 先看結論

- **編程品質最好的是 Kimi K3.1 Pro，最划算的是 DeepSeek V4.1-Flash 1214**（第 2 節）。
- **便宜的模型用 API，貴的模型用月租**：Qwen4-35B-A3B 與 DeepSeek 用 API 就很便宜；Kimi、GLM 每天用時，月租可能較划算，前提是額度夠（第 4、5 節）。
- **資料不能送出公司才考慮自架**：單卡能跑的 Qwen4-35B-A3B 適合簡單任務，複雜任務的分數落後一大截（第 6 節）。
- **code review 不要全靠便宜模型**：公開測試裡領先的開放模型也漏掉約三成的 bug，約一半的回報是誤報（第 3 節）。
- **先用 10 個自己做過的真實任務測**，人工修改的時間通常比 token 費用貴。

---

## 1. 哪家是哪家

| 中文名 | 模型 | 公司 | 目前的主力 | 權重與授權 |
|---|---|---|---|---|
| **千問（通義千問）** | Qwen | 阿里巴巴 | Qwen4-Max | 沒有公開權重 🔎 |
| | | | Qwen4-35B-A3B、Qwen3.8-27B | 可下載，Apache 2.0 🔎 |
| 深度求索 | DeepSeek | 深度求索 | V4.1-Flash 1214 | 可下載，MIT 🔎 |
| Kimi | Kimi | 月之暗面（Moonshot AI） | K3.1 Pro | 可下載，自訂授權 🔎 |
| 智譜 | GLM | 智譜（Z.ai） | GLM-5.3 | 可下載，自訂授權（類似 MIT，超大型業者另有條件）；GLM-5.3-Flash 為 MIT 🔎 |
| MiniMax | MiniMax | MiniMax（稀宇科技） | M4 | 截至 2026-12-08 尚未公開權重與授權 🔎 |

沒有比較：百度的文心（ERNIE）、字節跳動的豆包、騰訊的混元（Hy）。小度是百度的語音助理與智慧硬體品牌，不是大型語言模型。

---

## 2. 編程能力

![圖：Terminal-Bench 4.1 分數：Kimi K3.1 Pro 68.2、DeepSeek V4.1-Flash 1214 61.1、MiniMax M4 56.6、Qwen4-Max 47.5、GLM-5.3 40.9、Qwen4-35B-A3B 21.2；分數來自不同網站，只能看大方向](figures/china-models-coding.svg)

Terminal-Bench 4.1 測的是在終端機完成實際工程任務。

| 模型 | 分數 | 注意 |
|---|---|---|
| **Kimi K3.1 Pro** | **68.2** 🔎 | ⚠️ 另一個榜是 59.7 |
| **DeepSeek V4.1-Flash 1214** | **61.1** ⚠️ | 只有兩個第三方來源，官方 changelog 的摘要沒有這個數字；改版前的分數有 32.3 與 39.2 兩種說法 |
| MiniMax M4 | 56.6 🔎 | 廠商公布 |
| Qwen4-Max | 47.5 🔎 | — |
| GLM-5.3 | 40.9 🔎 | — |
| Qwen4-35B-A3B | 21.2 🔎 | 可單卡自架 |

- 對照：Claude Code 搭配 Opus 5.5 約 65.8、GPT-6.3 Astra 約 66.7（🔎）。
- ⚠️ 數字來自不同網站，測試工具與設定不一定相同，差幾分不代表真的有差。

**千問兩個可自架的小模型**：

| 項目 | Qwen4-35B-A3B | Qwen3.8-27B |
|---|---|---|
| DeepSWE v1.1（官方圖表，🔎） | 61.8 | 42.2 |
| Terminal-Bench 4.1（🔎） | 21.2 | 5.6 |
| GPQA 知識推理（🔎） | 86.9 | 89.2 |
| 第三方實測（🔎） | 品質接近，耗時約三分之一 | 較慢，較常用完上下文 |

寫程式選 Qwen4-35B-A3B，比較確定的優勢是速度；一般問答可用 Qwen3.8-27B。

---

## 3. code review 能力

同一個測試、121 個 bug，每個模型只跑一次（🔎 Kodus）：

| 模型 | 抓到的 bug（recall） | 回報正確率（precision） |
|---|---|---|
| Kimi K3.1 Pro | 68.6%（83 個） | 49.1% |
| GLM 5.3 | 約 41%（50 個） | 43.5% |

- 誤差可能有 10 到 20 個百分點；另一個題庫的測試裡，同一個 Kimi 是 recall 53.8%、precision 75.2%，兩者不能互比。
- ⚠️ 沒查到 DeepSeek V4.1-Flash 1214、MiniMax M4、Qwen4-35B-A3B、Qwen3.8-27B 的 code review 數據。
- **建議**：便宜模型只當第一輪初篩，重要的 PR 用較強的模型再看一次，最後由人決定；不要讓它自動核准。只給 diff 與相關檔案，要求每個問題附檔案、行號與會出錯的情境。

---

## 4. API 價格

每 1M token，美元；單次成本為輸入 20K、輸出 2K、不算快取（【推論】）：

| 模型 | 輸入 | 快取輸入 | 輸出 | 單次成本 |
|---|---|---|---|---|
| Qwen4-35B-A3B | $0.06 | $0.003 | $0.36 | $0.002（0.06 元） |
| **DeepSeek V4.1-Flash** | $0.30 | $0.006 | $1.20 | $0.008（0.28 元） |
| MiniMax M4 | $0.80 | $0.05 | $3.10 | $0.022（0.73 元） |
| GLM-5.3 | $1.40 | $0.26 | $4.40 | $0.037（1.2 元） |
| Qwen4-Max | $1.50 | 沒查到 | $4.50 | $0.039（1.3 元） |
| Kimi K3.1 Pro | $2.00 | $0.20 | $10.00 | $0.060（2.0 元） |

價格為 🔎；DeepSeek 是尖峰價，離峰減半，1214 改版後價格不變（✅ 官方 changelog 摘要）。

---

## 5. 月租還是 API

### 5.1 月租方案（🔎）

| 廠商 | 方案 | 每月 | 約台幣 |
|---|---|---|---|
| 阿里 | Token Plan：Lite／Essential／Standard／Pro | $6／10／18／43 | 200／330／590／1,420 |
| 阿里 | 團隊席位（每人） | $20／75 | 660／2,480 |
| 智譜 | GLM Coding Plan：Lite／Pro／Max | $18／80／168 | 590／2,640／5,550 |
| Kimi | Plus／Pro／Max／Ultra（含 Kimi Code） | $19／39／99／199 | 630／1,290／3,270／6,570 |
| MiniMax | M Plan：Go／Explore／Build | $22／55／132 | 730／1,820／4,360 |
| DeepSeek | **沒有月租**，預付儲值 | — | — |

- ⚠️ 阿里的 Pro 有來源寫 $68；團隊版支援的模型清單沒看到 Qwen4 系列。
- ⚠️ 有第三方網站販售「DeepSeek Coding Plan」，無法確認是官方產品，不建議購買。

### 5.2 哪個划算

![圖：重度使用時每人每月 API 費用：Qwen4-35B-A3B 約 5 美元、DeepSeek V4.1-Flash 約 20 美元、MiniMax M4 約 58 美元、GLM-5.3 約 127 美元、Kimi K3.1 Pro 約 167 美元；用量與八成快取命中率為假設值](figures/china-models-api-cost.svg)

【推論】每人每月 API 費用，假設 80% 的輸入命中快取：一般為輸入 44M、輸出 0.88M token；重度為輸入 220M、輸出 4.4M token。

| 模型 | 一般 | 重度 | 最低月租 | 傾向 |
|---|---|---|---|---|
| Qwen4-35B-A3B | $1（31 元） | $5（157 元） | $6 | **API** |
| DeepSeek V4.1-Flash | $4（129 元） | $20（645 元） | 無 | **API** |
| MiniMax M4 | $12（381 元） | $58（1,904 元） | $22 | 一般用 API，重度看月租額度 |
| GLM-5.3 | $25（837 元） | $127（4,186 元） | $18 | **月租** |
| Kimi K3.1 Pro | $33（1,105 元） | $167（5,523 元） | $19 | **月租** |

- ⚠️ **最大的不確定是月租額度**：各家用點數或 5 小時、每週上限計算，沒查到能換算成多少 token。「月租划算」的前提是額度夠用。
- 月租多半供個人互動使用；自動 code review、接進公司系統應該用 API，並先看條款。
- 先不要買年約。

---

## 6. 自架

【推論】每月成本為顯卡加主機（約 8 到 13 萬）分 36 個月攤提，再加上班時間電費，**不含維運人力**：

| 方案 | 顯卡（台灣報價 🔎） | 每月 | 能跑 |
|---|---|---|---|
| RTX 5090（32GB） | 約 16–18 萬 | 約 7,500 元 | Qwen4-35B-A3B、Qwen3.8-27B 量化版 |
| RTX PRO 6000（96GB） | 約 48–55 萬 | 約 17,500–19,500 元 | 上述模型較高精度、多人共用 |

- 4-bit 記憶體需求（🔎）：Qwen3.8-27B 約 17–18GB，Qwen4-35B-A3B 約 21–25GB；長上下文與多人同時使用會再增加。
- DeepSeek V4.1-Flash 權重約 510GB、Kimi K3.1 Pro 約 1.56TB（🔎），小公司不適合自架。
- 只比硬體，自架也比 Qwen4-35B-A3B 的 API 貴得多，所以自架的理由是**資料不能送出公司**，不是省錢。

---

## 7. 怎麼選

| 情況 | 建議 |
|---|---|
| 日常寫程式、控制成本 | DeepSeek V4.1-Flash API |
| 困難、長時間的任務 | Kimi K3.1 Pro；每天用先買一個月 Plus 試額度 |
| 大量簡單任務（小修改、補測試、分類） | Qwen4-35B-A3B API |
| 自動 code review | API 初篩，加較強的模型與人工確認 |
| 資料不能送出公司 | Qwen4-35B-A3B 自架，接受能力落差 |

**導入步驟**：

1. 確認公司政策：程式碼能不能送到這些廠商；官方 API 與月租都會把資料送出去。
2. 拿 10 個做過的真實任務，讓 DeepSeek 與 Kimi 各跑一次，記錄一次做對的比例、人工修改時間與花費。
3. 用 API 跑兩週，記錄 token 用量與快取命中率，再換掉第 5.2 節的假設值，決定要不要月租。

---

## 8. 驗證說明與限制

- 全部來自搜尋摘要，沒有開啟原文、沒有實測；第 4 到 6 節的成本由我計算，用量、快取命中率、攤提年限與主機價格都是假設。
- **沒查到**：月租額度對應的 token 數、多數模型的 code review 數據、Qwen4-Max 的快取價、這些模型的繁體中文評測。
- **來源矛盾**：Kimi 的 Terminal-Bench 分數、DeepSeek 改版前的分數、阿里 Pro 方案價格。
- **與 [DeepSeek-Kimi](DeepSeek-Kimi.md) 不一致**：那篇（2026-12-19）寫 DeepSeek 授權沒查到、V4.1-Flash 用 FP4 約 276GB；本篇查到的是 MIT 授權、權重約 510GB。那篇尚未更新，由作者決定怎麼改。
- 台灣顯卡報價的日期不明，下單前要重新詢價。

---

## 9. 參考

- 編程：[Terminal-Bench 4.1（AA）](https://www.benchleader.com/benchmarks/aa_terminalbench_41)、[trustthebench](https://trustthebench.com/benchmarks/terminal-bench-4-1)、[llmrun](https://llmrun.dev/benchmark/terminal-bench-4-1)、[MiniMax M4 比較](https://felloai.com/minimax-m4/)、[DeepSeek 1214](https://explainx.ai/blog/deepseek-v4-1-flash-1214-terminal-bench-4-1-61-open-weights-computer-use-parallel-tool-calls-december-2026)、[DeepSeek changelog 彙整](https://aichangelog.dev/deepseek)、[Best AI Coding Agents](https://www.morphllm.com/best-ai-coding-agents-2026)、[Qwen4-35B-A3B 與 Qwen3.8-27B 分數](https://apidog.com/blog/qwen-4-35b-a3b-vs-qwen-3-8-27b/)、[The New Stack 實測](https://thenewstack.io/qwen4-qwen38-coding-comparison/)。
- code review：[Kodus 開放模型測試](https://kodus.io/en/open-source-llms-for-code-review/)、[Kodus 綜合測試](https://kodus.io/en/best-llms-for-code-review/)。
- 價格：[DeepSeek 官方 changelog](https://api-docs.deepseek.com/updates/)、[DeepSeek](https://benchlm.ai/deepseek/api-pricing)、[Kimi](https://benchlm.ai/moonshot/api-pricing)、[中國模型 API 價格](https://devtk.ai/en/blog/chinese-ai-models-api-pricing-2026/)、[GLM、DeepSeek、Kimi 快取價](https://devtk.ai/en/blog/glm-5-3-vs-deepseek-v4-kimi-k3-2026/)、[MiniMax M4](https://www.orcarouter.ai/blog/minimax-m4-release)、[Qwen4](https://deepinfra.com/blog/qwen4-api-pricing)、[阿里雲 Token Plan](https://www.alibabacloud.com/help/en/model-studio/token-plan-personal-overview)、[月租比較](https://www.morphllm.com/coding-plan)、[阿里月租](https://planyield.dev/pricing/alibaba-model-studio/)。
- 授權與自架：[GLM-5.3 與 Qwen4-Max](https://llm-stats.com/models/compare/glm-5.3-vs-qwen4-max)、[MiniMax M4 權重狀態](https://venturebeat.com/technology/minimax-m4-is-here-a-new-frontier-model-optimized-for-non-nvidia-chips-with-open-weights-to-come)、[DeepSeek V4.1 硬體與授權](https://sysart.consulting/insights/deepseek-v4-1-self-hosting/)、[Qwen 4 自架](https://sysart.consulting/insights/qwen-4-self-hosting/)、[台灣 RTX 50 報價](https://www.blocktempo.com/taiwan-graphics-card-price-list-rtx-5090-doubles-nvidia-msrp/)、[台灣 RTX PRO 6000 報價](https://lychee.tw/zh-TW/shop/rtx-6000-pro)。
- 匯率：[中央社 2026-12-21](https://www.cna.com.tw/news/afe/202612210181.aspx)。
