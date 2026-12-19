# acme-core（示範）

全員啟用的共同 plugin：

- `knowledge-navigator` skill：知識導覽，告訴 Claude 哪個主題用哪個領域的 skill，或去文件檢索服務查哪個領域；導覽表由 `tools/kb_route.py` 產生。
- `acme-docs` MCP server：唯讀的文件檢索（`list_domains`、`search`、`get_doc`），依 audience 過濾。這裡用本機 stdio 示範，需要 Python 3.10 以上與 `pip install mcp`；正式環境改成遠端 HTTP server。

安裝時要設兩個值：`docs_dir`（文件 repo 的絕對路徑）與 `role`（示範用的角色，不是安全邊界）。
