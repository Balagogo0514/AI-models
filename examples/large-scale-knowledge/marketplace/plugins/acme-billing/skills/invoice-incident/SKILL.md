---
name: invoice-incident
description: 發票開立失敗時的排查與升級：依錯誤碼判斷先做什麼、何時升級。只在值班人員明確輸入 /acme-billing:invoice-incident 時使用，不要自動觸發。
disable-model-invocation: true
---

# 發票事故排查（只手動叫用）

## 最重要的規則（先看這裡）

- 先依錯誤碼分類，再決定處理方式；不要直接重送大量發票。
- 同一錯誤連續失敗三次就升級給值班主管。

## 步驟

1. 收集錯誤碼、發生時間、影響的發票數量。
2. 查下表的錯誤碼對照，照「先做什麼」處理。
3. 對照表沒有的錯誤碼，用 `acme-docs` 的 `search` 查 billing 領域，查不到就升級。

## 參考資料

<!-- kb:references:start -->
| 檔案 | 內容 | 什麼時候讀 | 更新日期 |
|---|---|---|---|
| `references/billing-invoice-error-codes.md` | 發票錯誤碼對照 | 看到發票開立失敗的錯誤碼時 | 2026-09-30 |
<!-- kb:references:end -->
