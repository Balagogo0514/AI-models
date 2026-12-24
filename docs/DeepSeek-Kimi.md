# DeepSeek 與 Kimi：架構、訓練、效能、價格與選型

> 資料日期：2026-12-19；V4.1-Flash 的總參數、授權、權重大小與自架門檻為 2026-12-23 更新  
> 範圍：比較 DeepSeek（V4、V4.1-Flash、V4-Pro）與 Moonshot 的 Kimi（K3、K3.1 Pro）兩個開放權重模型家族：產品線、架構、訓練、效能、價格、授權與自架門檻，以及怎麼選。**這是比較與選型筆記，不是實測。**  
> 讀法：**✅** 來源是官方技術報告、模型卡或官方公告，但**我只讀到搜尋結果的摘要，沒有開啟原文**；**🔎** 來源是第三方（彙整網站、媒體、部落格）；**⚠️** 來源互相矛盾，或沒查到；**【推論】** 是我從已知數字推算，沒有直接依據。  
> ⚠️ **這份筆記的所有內容都來自網路搜尋摘要**；我沒有開啟任何官方頁面，也沒有呼叫任何一家的 API。價格與 benchmark 多來自第三方彙整網站，各來源有出入，只能看方向。

## 先看結論

- **DeepSeek 主打效率**：每個 token 只啟用很少的參數，再把 KV cache 壓到極小，所以快又便宜。V4.1-Flash 的輸出單價大約是 Kimi 的 1/8 到 1/12（🔎）。
- **Kimi 主打規模和長任務**：總參數 2.8T、每 token 啟用 104B，訓練重點是百萬 token 的 agent 任務（✅）。單 token 成本高得多，但長上下文和長時間工具操作是它的強項。
- **怎麼選**：量大、要便宜、要快，選 DeepSeek V4.1-Flash；長時間 agent、終端操作、長文件，選 Kimi K3.1 Pro。兩者的 benchmark 互有勝負，沒有一方全面領先（第 5 節）。
- **先確認一件事**：資料能不能送到這兩家的 API。兩家都是中國公司；不能送出就要自架，而 Kimi 光權重就約 1.56 TB，自架門檻高得多（第 7 節）。

---

## 1. 產品線與時間軸

| 時間 | DeepSeek | Kimi（Moonshot） | 依據 |
|---|---|---|---|
| 2026-04 | V4 技術文件發佈：V4-Pro（1.6T 總參數／49B 啟用）、V4-Flash（284B／13B），原生 1M context | — | ✅ 模型卡、技術報告 |
| 2026-07 | — | 7/16 發佈 K3，7/27 開放權重 | 🔎 媒體 |
| 2026-09 | 9/10 發佈 V4.1-Flash；舊 V4-Flash 停用，呼叫舊名稱會導向 V4.1-Flash | — | ✅ 官方公告 |
| 2026-10～11 | API 目前對應 V4-Pro-0813 與 V4.1-Flash | 10/23 K3.1 Pro 上 API；11 月初開放權重（11/2 或 11/4，來源不一） | 🔎 |

- ⚠️ 搜尋結果裡**沒有「V4.1-Pro」**；Pro 線仍是 V4-Pro。
- ⚠️ 名稱交錯：V4-Flash、V4.1-Flash、V4.1-Flash-1017、K3、K3.1 Pro。API 別名會轉向新版，寫程式時要固定版本並看官方 changelog。

---

## 2. 架構

### 2.1 規格比較

| 面向 | DeepSeek V4.1-Flash | Kimi K3／K3.1 Pro |
|---|---|---|
| 總參數 | 骨幹 552B MoE（✅）；另有約 196B 的 Engram 記憶參數，合計約 748B，Hugging Face 統計的儲存參數為 763B（🔎） | 2.8T MoE（✅） |
| 每 token 啟用 | **輸入 8B、輸出 16B**（✅） | **104B**（✅）；⚠️ 一篇社群文章寫約 50B，與官方模型卡不符 |
| 骨幹 | 40 層 Causal Encoder–Decoder：20 層 encoder ＋ 20 層 decoder（✅） | 93 層，其中 1 層 dense（✅） |
| 專家配置 | ⚠️ 沒查到 | 896 個路由專家、每 token 選 16 個、2 個共享專家；Stable LatentMoE（✅） |
| 注意力 | 前 2 層滑動窗口，其餘用 Compressed Sparse Attention 2；另有 Hierarchical Sparse Indexer（✅） | **69 層 Kimi Delta Attention（KDA）＋ 24 層 Gated MLA**，約 3:1 交錯（✅） |
| 其他 | Single-Pass mHC、Engram、DSpark（✅） | Attention Residuals（AttnRes），改善深層網路的訊號衰減（✅） |
| KV cache | HBM 用量為前代的 1/4、SSD 為 1/8（✅） | 混合架構相對全 MLA 最多省 75%（Kimi Linear 的實驗，見 [Transformer-Attention](Transformer-Attention.md) 第 13 節） |
| 上下文 | 1M；最大輸出 384K（🔎 阿里雲） | 1,048,576（✅） |
| 多模態 | 自訓的 DeepSeek-ViT，最高約 1344×1344（✅） | 約 401M 參數的視覺編碼器（✅） |

V4-Pro 的細節（專家配置、注意力層數）這次沒查到。

### 2.2 每 token 啟用的參數量

![圖：四個 MoE 模型每 token 啟用的參數：DeepSeek V4-Flash 13B、V4.1-Flash 輸入 8B 輸出 16B、V4-Pro 49B、Kimi K3 104B；啟用比例都在 1% 到 5%](figures/deepseek-kimi-active.svg)

【推論】兩家的**啟用比例**相近（1%–5%），差別在**絕對量**：Kimi 每 token 啟用 104B，約是 V4.1-Flash（8B–16B）的 6.5 到 13 倍。每 token 的運算量與要讀的權重大致跟啟用參數成正比，這是 Kimi 單 token 較慢、較貴，以及 DeepSeek Flash 快的主因。

### 2.3 兩條不同的效率路線

![圖：DeepSeek V4.1-Flash 的 40 層 encoder–decoder，前 2 層滑動窗口、其餘 CSA 2；Kimi K3 的 69 層 KDA 與 24 層 Gated MLA 約 3:1 交錯（交錯順序為示意）](figures/deepseek-kimi-attention.svg)

- **DeepSeek：壓縮每一層的 KV，壓低每 token 成本。**
  - V4 的三項主要變更是混合注意力、Manifold-Constrained Hyper-Connections（mHC）與沿用 V3 的 Multi-Token Prediction（✅ 模型卡）。
  - mHC 把殘差連接的映射限制在雙隨機矩陣構成的流形（Birkhoff polytope）上，讓訊號傳遞更穩定（✅）。
  - 注意力是 CSA（沿序列壓縮 KV，再做 DeepSeek Sparse Attention）加 HCA（更重的壓縮，配 dense 注意力）（✅）。
  - NVIDIA 的資料說，V4-Flash 相較 V3.2，單 token 推論 FLOPs 減 73%、KV cache 記憶體負擔減 90%（🔎 廠商數字）。
  - V4.1-Flash 再改成 encoder–decoder，讓輸入與輸出階段啟用不同數量的參數（✅）。
- **Kimi：讓長序列可負擔，同時保留全域檢索。**
  - 多數層用 KDA：以 delta rule 更新固定大小的狀態，成本接近線性。
  - 每隔幾層插一層 Gated MLA，恢復對任意歷史 token 的精確檢索。
  - 機制細節已整理在本庫 [Transformer-Attention](Transformer-Attention.md) 第 13 節與 [Long-Context-Note](Long-Context-Note.md)，數字與本節一致。
- ⚠️ **Engram 是否在 V4**：兩份第三方說法認為原版 V4 技術報告沒有 Engram，另一篇認為有（但像是在描述發佈前的研究論文）；V4.1-Flash 的論文則把 Engram 列為元件。較合理的讀法是 Engram 出現在 V4.1-Flash，而非原版 V4。

---

## 3. 訓練

| 面向 | DeepSeek V4 | Kimi K3 |
|---|---|---|
| 優化器 | Muon，在 1.6T 規模使用（🔎 Hugging Face 討論串） | Per-Head Muon，加上 K2 引入的權重裁剪機制（✅ 技術報告 §2.5） |
| 預訓練資料量 | 超過 32T token（🔎 二手來源，要保留） | ⚠️ 沒查到 |
| 負載平衡 | ⚠️ 沒查到 | QB（✅ 技術報告 §2.3.3） |
| 後訓練 | 延續 V3 的 MTP（✅） | 一般、agent、程式三個領域的 RL，支援多個推理強度；co-located RL 系統，sandbox 可續跑，支援百萬 token 的 agent 軌跡（✅） |
| 訓練成本 | ⚠️ 沒查到 | ⚠️ 沒查到 |

- 兩家都轉向 Muon 優化器。
- Kimi 的獨特之處是 **RL 基礎設施直接針對長時間 agent 任務設計**，這和第 5 節它在終端與長任務 benchmark 較強一致；但兩者的因果關係沒有被證明，這是【推論】。

---

## 4. 為什麼 DeepSeek Flash 快

DeepSeek Flash 快，**不只是因為參數比較少**：從 Transformer 骨幹、注意力、KV cache 到服務端，都針對推論效率重新設計。V4.1-Flash 的總參數甚至比上一代 Flash 多，官方仍說它更有效率。

### 4.1 三代模型比較

| 項目 | V4-Flash | V4-Pro | V4.1-Flash |
|---|---|---|---|
| 狀態 | 2026-09-10 停用，舊名稱導向 V4.1-Flash（✅） | 仍在 API（🔎 V4-Pro-0813） | 現行（✅） |
| 總參數 | 284B（✅） | 1.6T（✅） | 骨幹 552B（✅）；加上 Engram 約 748B（🔎） |
| 每 token 啟用 | 13B（✅） | 49B（✅） | 輸入 8B、輸出 16B（✅） |
| 上下文 | 1M（✅） | 1M（✅） | 1M（🔎 阿里雲） |
| 架構 | MoE | MoE | MoE ＋ Causal Encoder–Decoder（✅） |
| 注意力與 KV | CSA ＋ HCA（✅ V4 模型卡）；相較 V3.2，KV cache 減 90%（🔎 NVIDIA） | CSA ＋ HCA（✅ V4 模型卡） | CSA 2 ＋ Hierarchical Sparse Indexer；KV cache 為前代的 1/4 HBM、1/8 SSD（✅） |

### 4.2 不只是參數少

要分清楚總參數和啟用參數。V4.1-Flash 相對 V4-Flash：

- **總參數變多**：552B 對 284B，約 1.9 倍。
- **輸入階段（prefill）啟用變少**：8B 對 13B。
- **輸出階段（decode）啟用反而變多**：16B 對 13B。

【推論】所以如果 V4.1-Flash 生成 token 的速度真的比上一代快，主因不會是參數量，而是 KV cache 再壓縮（HBM 1/4、SSD 1/8）與注意力設計（CSA 2、Hierarchical Sparse Indexer）。decode 每生成一個 token 都要讀一次 KV cache，KV 越小，頻寬壓力越低。

- ⚠️ 「效率更高」目前只有 DeepSeek 官方的說法（公告標題「Smarter, Faster, More Efficient」）與 KV cache 數字，**沒有找到獨立的速度實測**。
- ⚠️ **Token 生成方式**：只查到 V4 延續 V3 的 Multi-Token Prediction（MTP）。V4.1-Flash 是否用 MTP 做推測解碼（speculative decoding）、DSpark 是什麼，都沒查到。

### 4.3 三個原因

把第 2 節與上面的比較收斂成三點：

1. **稀疏 MoE**：V4.1-Flash 每 token 只啟用 8B–16B，單 token 成本接近小型 dense 模型，容量卻是 552B 等級。
2. **KV cache 極小**：decode 階段的瓶頸通常是讀 KV cache 的頻寬。KV 越小，每秒能生成的 token 越多，同一張卡也能同時服務更多請求（【推論】，原理見 [Transformer-Attention](Transformer-Attention.md)）。
3. **服務端最佳化**：V4 的專家權重用原生 FP4；SGLang 與 vLLM 在發佈當天就支援（🔎 LMSYS）。

- ⚠️ 沒有找到 V4-Flash 延遲或吞吐量的獨立實測。搜尋結果裡的速度數字是 NVIDIA 對 V4-Pro 的說法：在 GB200 NVL72 上超過 150 tokens/sec/user。
- 「Flash」是 DeepSeek 的產品分級名稱，和 FlashAttention（GPU attention kernel 最佳化）無關。

---

## 5. 效能（只能看方向）

| 項目 | 結果 | 依據 |
|---|---|---|
| Deep-SWE v1.1（程式 agent） | V4.1-Flash 74.2%，V4-Flash 54.4%；作者稱略高於 Opus-5（74.0%）與 GPT-5.6 Sol（73.0%） | ✅ DeepSeek 自家技術報告；摘要沒顯示 K3 的分數 |
| 程式綜合 | 一家彙整網站說 Kimi 領先，另一家說 DeepSeek 領先 | 🔎 ⚠️ 互相矛盾，測試條件不同 |
| 長任務 agent | Kimi K3 42.8%，V4.1-Flash 40.1% | 🔎 |
| Terminal-Bench 4.0 | K3.1 Pro 67%，V4.1-Flash 34% | 🔎 |
| AutomationBench-AA | DeepSeek 略勝 | 🔎 同一篇文章 |
| 工具使用 | 一家彙整網站說 V4.1-Flash 領先 | 🔎 |

- 各家用的 harness、推理預算、嘗試次數不同，分數不能直接比；[Long-Context-Note](Long-Context-Note.md) 也提醒過 K3 的 benchmark 表混用多種 harness。
- 【推論】大致趨勢：**短到中型的程式任務兩者接近；長時間終端與 agent 任務 Kimi 較強。** 要做決定，用自己的案例集比（第 8 節）。

---

## 6. 價格

![圖：一次呼叫輸入 20K、輸出 2K 的成本：DeepSeek V4.1-Flash 尖峰約 0.0084 美元、離峰約 0.0042 美元，V4-Pro 離峰約 0.017 美元，Kimi K3.1 Pro 約 0.060 美元，Kimi K3 約 0.090 美元](figures/deepseek-kimi-cost.svg)

每 1M token 的單價，全部取自第三方彙整網站（🔎），**沒有對照兩家的官方定價頁**：

| 模型 | 輸入 | 輸出 | 快取命中輸入 |
|---|---|---|---|
| DeepSeek V4.1-Flash | $0.30（離峰 $0.15） | $1.20（離峰 $0.60） | $0.006（離峰 $0.003） |
| DeepSeek V4-Pro | 離峰 $0.66 | 離峰 $1.98 | — |
| Kimi K3.1 Pro | $2 | $10 | $0.20 |
| Kimi K3（舊旗艦） | $3 | $15 | — |

- ⚠️ Kimi 的價格各來源不一：K3 在 OpenRouter 的第三方主機輸入價從 $1.2 到 $3 都有；K3 與 K3.1 Pro 是否為不同產品，有的來源沒有分清楚。
- ⚠️ 有網站列出 V4.1-Flash 1017（TEE）為 $0.020／$0.200，像是特定版本或特定主機的價格，不是標準價。
- 【推論】一次呼叫（輸入 20K、輸出 2K，取自 [Claude-Coredump-Agent](Claude-Coredump-Agent.md) 的 `CaseBudget` 範例）：V4.1-Flash 約 $0.0084，Kimi K3.1 Pro 約 $0.06，大約 7 倍。對照本庫 [Claude-Model](Claude-Model.md)，Sonnet 5.5（$2／$10）同樣是 $0.06，**K3.1 Pro 的定價和 Sonnet 5.5 一樣**。

---

## 7. 授權與自架

| 面向 | DeepSeek | Kimi |
|---|---|---|
| 開放權重 | 有，V4-Pro、V4-Flash 在 Hugging Face（✅） | 有（✅） |
| 授權 | V4.1-Flash 權重為 **MIT**（🔎 多個來源，其中一個引用模型卡的授權行） | 自訂授權（Kimi K3 License／Kimi K3.1 Pro License），**不是 Apache 2.0，也不是 MIT**（🔎）。條款接近 MIT，但模型即服務（MaaS）業務 12 個月營收超過 $20M 要另簽協議，內部使用豁免（🔎） |
| 權重格式與大小 | V4.1-Flash：約 510 GB；專家權重 FP4，其餘多為 FP8，其中 Engram 表約 203 GB（🔎） | MXFP4，約 1.56 TB（🔎） |

【推論】自架門檻：

- **Kimi**：光權重就要 1.56 TB，單台 8 卡 H200（每卡 141 GB，共約 1.13 TB）放不下，還沒算 KV cache；需要多節點或更大記憶體的 GPU。
- **DeepSeek V4.1-Flash**：權重約 510 GB，vLLM 建議至少約 614 GB 的 GPU 記憶體（🔎），單台 8 卡 H200 放得下；有來源說把 Engram 表移到主機記憶體後，4 張 H200 就夠（🔎）。門檻比 Kimi 低，但仍是資料中心等級，小公司的單卡或雙卡機器跑不動完整版。

---

## 8. 怎麼選

![圖：選型決策圖：資料不能送出就自架，DeepSeek V4.1-Flash 門檻較低；長時間 agent、終端或長文件選 Kimi K3.1 Pro；量大或成本、延遲敏感選 DeepSeek V4.1-Flash；否則用自己的案例集比](figures/deepseek-kimi-choose.svg)

| 情境 | 建議 | 理由 |
|---|---|---|
| 大量、低成本的分類、摘要、初篩 | DeepSeek V4.1-Flash | 單次成本約 1/7（第 6 節），每 token 啟用量小 |
| 長時間 agent、終端操作、多步驟工具 | Kimi K3.1 Pro | 百萬 token agent RL（第 3 節），Terminal-Bench 領先（第 5 節） |
| 長文件、全庫程式碼閱讀 | Kimi | KDA ＋ Gated MLA 的混合架構，加上長任務訓練 |
| 資料不能出公司、要自架 | 有 8 卡伺服器時選 DeepSeek V4.1-Flash | 單台放得下；Kimi 需要多節點（第 7 節）。只有單卡時兩者都不適合，改看 [China-Models](China-Models.md) 第 6 節的小模型 |
| 對外提供商業模型服務 | 先看授權 | Kimi 有營收門檻條款；DeepSeek V4.1-Flash 是 MIT（🔎），上線前仍要看模型頁原文 |

**套到本庫的 coredump 成本漏斗**（[Claude-Coredump-Agent](Claude-Coredump-Agent.md) 第 6.3 節，【建議】）：

- 標準分析層用 V4.1-Flash，每案約 $0.008，遠低於 Sonnet 5.5 的 $0.06；深度分析層再考慮 Kimi 或 Claude。
- 但 coredump 是記憶體快照，可能含客戶資料。送到這兩家的 API 前，要先過公司的資料政策；自架開放權重可以避開這個問題。
- 換模型之前，用同一份案例集比較根因 Top-1／Top-3 與「無證據卻高信心」的比例，不要只看價格。

---

## 9. 風險

- **資料主權**：兩家都是中國公司，API 資料的去向與適用法規要由法務評估。
- **版本混亂**：API 別名會轉向新版（V4-Flash 已轉向 V4.1-Flash），評測與正式環境要固定版本。
- **benchmark 不可直接比**：多數比較來自彙整網站，harness、推理預算、嘗試次數都不同。
- **價格未經官方確認**：第 6 節的數字都來自第三方，上線前要看官方定價頁。
- **授權**：Kimi 的自訂授權對大型 MaaS 業者有條件；DeepSeek V4.1-Flash 查到的是 MIT，但來源是第三方，要以模型頁為準。

---

## 10. 驗證說明與限制

- 資料日期 2026-12-19。**所有內容都來自網路搜尋摘要，我沒有開啟任何原文**，也沒有呼叫任何一家的 API 或自架模型。
- 標 ✅ 的架構與訓練數字，來源是官方技術報告、模型卡、Hugging Face 模型卡或官方公告的摘要；標 🔎 的價格、benchmark、發佈日期與授權條款，來源是第三方。
- **沒查到的項目**：兩家的訓練成本、Kimi 的預訓練 token 數、V4.1-Flash 的專家配置、V4-Pro 的架構細節、V4-Flash 速度的獨立實測、Kimi 官方定價頁。
- **2026-12-23 更正**：原本寫 DeepSeek 授權沒查到、V4.1-Flash 用 FP4 約 276 GB；後者只用 552B 骨幹推算，漏掉 Engram 與 FP8 的部分，實際權重約 510 GB。總參數 552B 與約 748B 的差別在有沒有計入 Engram，不是矛盾。更正內容同樣只讀到搜尋摘要。
- **來源互相矛盾的項目**：Engram 是否在原版 V4、Kimi K3 啟用參數（104B 或約 50B）、K3.1 Pro 權重開放日期、程式 benchmark 的勝負、Kimi 價格。
- 第 2.2、6、7 節的倍數、單次成本與硬體估算是我算的（【推論】），算式寫在各節。
- 圖：四張圖都整理自本文既有內容；[deepseek-kimi-attention.svg](figures/deepseek-kimi-attention.svg) 裡 Kimi 的層交錯順序是示意，只確定 69:24 的數量。

---

## 11. 參考

- 本庫：[Transformer-Attention](Transformer-Attention.md)（MLA、KDA、Kimi K3 混合架構）、[Long-Context-Note](Long-Context-Note.md)（Kimi K3 的長上下文）、[Scaling-Laws](Scaling-Laws.md)（MoE）、[Claude-Model](Claude-Model.md)（價格對照）、[Claude-Coredump-Agent](Claude-Coredump-Agent.md)（成本漏斗）、[AI-Learning-Resources](AI-Learning-Resources.md)（DeepSeek 學習資源）。
- DeepSeek（✅，只讀到摘要）：[DeepSeek-V4 技術報告](https://arxiv.org/pdf/2606.19348)、[DeepSeek-V4.1-Flash 論文](https://arxiv.org/pdf/2609.19969)、[DeepSeek V4 模型卡](https://fe-static.deepseek.com/chat/transparency/deepseek-V4-model-card-EN.pdf)、[V4.1-Flash 官方公告](https://api-docs.deepseek.com/news/news260910.md)、[NVIDIA NIM：deepseek-v4.1-flash](https://docs.api.nvidia.com/nim/reference/nvidia-deepseek-v4_1-flash)、[NVIDIA NIM：DeepSeek-V4-Flash](https://docs.api.nvidia.com/nim/reference/deepseek-ai-deepseek-v4-flash)、[阿里雲 Model Studio：deepseek-v4.1-flash](https://www.alibabacloud.com/help/en/model-studio/deepseek-v4-1-flash)。
- DeepSeek（🔎）：[NVIDIA 技術部落格](https://developer.nvidia.com/blog/build-with-deepseek-v4-using-nvidia-blackwell-and-gpu-accelerated-endpoints)、[LMSYS：DeepSeek V4 day-0 支援](https://www.lmsys.org/blog/2026-04-25-deepseek-v4)、[Hugging Face：V4-Pro 技術報告討論](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/discussions/129)、[Kili：DeepSeek V4 Guide](https://kili-technology.com/blog/data-story-deepseek-v4)、[WaveSpeed：DeepSeek V4](https://wavespeed.ai/blog/posts/deepseek-v4-everything-we-know-about-the-upcoming-coding-ai-model/)、[Morph：DeepSeek V4](https://www.morphllm.com/deepseek-v4)。
- Kimi（✅，只讀到摘要）：[moonshotai/Kimi-K3 · Hugging Face](https://huggingface.co/moonshotai/Kimi-K3)、[Kimi K3 技術報告](https://raw.githubusercontent.com/MoonshotAI/Kimi-K3/main/k3_tech_report.pdf)。
- DeepSeek V4.1-Flash 授權與硬體（🔎，2026-12-23）：[Sysart](https://sysart.consulting/insights/deepseek-v4-1-self-hosting/)、[Yotta Labs](https://www.yottalabs.ai/post/deepseek-v4-1-flash-hardware-requirements-gpu-memory-2026)、[Enzu](https://enzu.com/deepseek-v4-1-flash-gpu-requirements.php)、[Engram 量化論文](https://arxiv.org/pdf/2610.35985)。
- Kimi（🔎）：[MarkTechPost：Kimi K3 發佈](https://www.marktechpost.com/2026/07/16/moonshot-ai-releases-kimi-k3-a-2-8-trillion-parameter-open-moe-model-with-kimi-delta-attention-and-1m-context/)、[Morph：Kimi K3.1](https://www.morphllm.com/kimi-k3-1)、[AICoder：K3.1 Pro 開放權重與授權](https://www.aicoder.com/news/news-20261104-kimi-k3-1-pro-open-weights-released-hugging-face-2-8t-mxfp4-license-20m-maas-clause)、[Geopolitechs：K3 權重與技術報告](https://www.geopolitechs.org/p/moonshot-released-kimi-k3-model-weights)。
- 比較與價格（🔎）：[Gradually：V4.1-Flash vs Kimi K3](https://www.gradually.ai/en/llm-comparison/deepseek-v4.1-flash-vs-kimi-k3/)、[Gate.AI：K3.1 Pro vs V4.1-Flash](https://gate.ai/blog/kimi-k3.1-pro-vs-deepseek-v4.1-flash-performance-coding-api-costs)、[The Model Beat](https://themodelbeat.com/models/compare/deepseek-v4-1-flash-vs-kimi-k3)、[BenchLM：DeepSeek API Pricing](https://benchlm.ai/deepseek/api-pricing)、[Shattered.io：DeepSeek vs Kimi 價格](https://shattered.io/deepseek-api-pricing-vs-kimi-k3-1-pro-cached-input-0-006-vs-0-20-2026/)、[Fello AI：Kimi vs DeepSeek](https://felloai.com/kimi-vs-deepseek/)。
