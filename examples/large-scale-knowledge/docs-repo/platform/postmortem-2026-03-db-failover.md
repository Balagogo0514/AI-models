---
id: platform-postmortem-2026-03-db-failover
title: 2026-03 資料庫切換事故檢討
domain: platform
type: corpus
owner: platform-team
updated: 2026-04-02
audience: [engineering]
---
# 2026-03 資料庫切換事故檢討（示範，只有工程可見）

主資料庫切換後，連線池沒有重新解析 DNS，導致 12 分鐘寫入失敗。改善：連線池設定 DNS TTL，並在演練中加入切換測試。
