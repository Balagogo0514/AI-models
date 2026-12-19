<!-- 由 tools/kb_route.py 從文件 repo 同步，不要手動修改 -->
<!-- 來源：platform/rollback-guide.md；id：platform-rollback-guide；owner：platform-team；更新：2026-12-01 -->
# 部署回復指南（示範）

1. 先停止流量切換，保留現場。
2. 用上一個版本的映像檔重新部署。
3. 資料庫遷移不可逆時，改走前進修正（forward fix），並通知值班主管。
