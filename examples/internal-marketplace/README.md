# 範本 marketplace（示範）

這是公司內部 marketplace 與 plugin 的範本，只有示範用的通用內容。

## 結構

- `.claude-plugin/marketplace.json`：列出有哪些 plugin。
- `plugins/<名稱>/.claude-plugin/plugin.json`：plugin 的 manifest（只有它放在 `.claude-plugin/` 裡）。
- `plugins/<名稱>/skills/<skill>/SKILL.md`：skill；長資料放同目錄的附帶檔。

## 約定

- **依領域或負責團隊拆 plugin**，每個 plugin 一個 owner。
- **skill 描述格式**：做什麼＋什麼時候用＋不要用在什麼情況；觸發條件放最前面（描述與 `when_to_use` 合計最多 1,536 字元）。
- **本文短、附帶檔長**；重要規則放 `SKILL.md` 最前面（壓縮後只保留開頭）。
- **只想手動用的**設 `disable-model-invocation: true`，描述不進 context。
- 條目的 `name` 要與 plugin 的 `plugin.json` 的 `name` 一致；marketplace 的 `name` 要選別人不太會用的。
- 規定與慣例放各專案的 `CLAUDE.md` 與 `.claude/rules/`；plugin 根目錄的 `CLAUDE.md` 不會被載入。

## 驗證

```bash
claude plugin validate ./examples/internal-marketplace
claude plugin validate ./examples/internal-marketplace/plugins/example-engineering
claude plugin marketplace add ./examples/internal-marketplace
claude plugin install example-engineering@example-marketplace
claude plugin details example-engineering
```

## 沒有驗證的

skill 實際被模型觸發、描述是否選得準，需要呼叫模型；這份範本沒有測。
