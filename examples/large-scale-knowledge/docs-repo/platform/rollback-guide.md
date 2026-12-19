---
id: platform-rollback-guide
title: 部署回復指南
domain: platform
type: reference
owner: platform-team
updated: 2026-12-01
audience: [all]
skill: deploy-checklist
when: 部署失敗或指標異常、需要回復時
---
# 部署回復指南（示範）

1. 先停止流量切換，保留現場。
2. 用上一個版本的映像檔重新部署。
3. 資料庫遷移不可逆時，改走前進修正（forward fix），並通知值班主管。
