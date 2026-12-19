"""範例的測試：frontmatter 檢查、搜尋與權限過濾、路由腳本、1000 份規模、MCP 端到端。

執行：python3 -m unittest discover -s tests -v（在 examples/large-scale-knowledge/ 底下）
MCP 端到端測試需要 `pip install mcp`；沒裝會略過。
"""
import asyncio
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SERVERS = ROOT / "marketplace" / "plugins" / "acme-core" / "servers"
DOCS = ROOT / "docs-repo"
sys.path.insert(0, str(SERVERS))
sys.path.insert(0, str(ROOT / "tools"))

from docs_index import Index, lint, parse_frontmatter, tokenize  # noqa: E402
import make_synthetic  # noqa: E402


class FrontmatterTest(unittest.TestCase):
    def test_parse_list_and_scalar(self):
        meta, body = parse_frontmatter("---\nid: a-b\naudience: [all, finance]\n---\n# T\n")
        self.assertEqual(meta["id"], "a-b")
        self.assertEqual(meta["audience"], ["all", "finance"])
        self.assertEqual(body, "# T\n")

    def test_lint_catches_problems(self):
        errs = lint({"id": "Bad_ID", "title": "t", "domain": "x", "type": "procedure",
                     "owner": "o", "updated": "2026/1/1", "audience": "all"})
        joined = "\n".join(errs)
        for expected in ("kebab-case", "type 必須是", "YYYY-MM-DD", "audience 要用清單"):
            self.assertIn(expected, joined)

    def test_reference_needs_skill_and_when(self):
        base = {"id": "a", "title": "t", "domain": "x", "type": "reference",
                "owner": "o", "updated": "2026-01-01", "audience": ["all"]}
        joined = "\n".join(lint(base))
        self.assertIn("要指定 skill", joined)
        self.assertIn("when", joined)

    def test_sample_docs_all_pass(self):
        _, problems = Index.load(DOCS)
        self.assertEqual(problems, {})


class SearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index, _ = Index.load(DOCS)

    def test_tokenize_cjk_bigrams(self):
        self.assertEqual(tokenize("退款規定 API"), ["api", "退款", "款規", "規定"])

    def test_search_finds_rule(self):
        hits = self.index.search("退款 主管核准", role="general")
        self.assertIn("billing-refund-rules", [d.id for _, d in hits[:3]])

    def test_domain_filter(self):
        hits = self.index.search("回復", role="general", domain="platform")
        self.assertTrue(hits)
        self.assertTrue(all(d.meta["domain"] == "platform" for _, d in hits))

    def test_role_filter_on_search_and_get(self):
        doc_id = "platform-postmortem-2026-03-db-failover"
        general = [d.id for _, d in self.index.search("資料庫 切換", role="general")]
        engineering = [d.id for _, d in self.index.search("資料庫 切換", role="engineering")]
        self.assertNotIn(doc_id, general)
        self.assertIn(doc_id, engineering)
        self.assertIsNone(self.index.get(doc_id, "general"))
        self.assertIsNotNone(self.index.get(doc_id, "engineering"))


class RouteTest(unittest.TestCase):
    def run_route(self, root, mode="check"):
        return subprocess.run([sys.executable, str(root / "tools" / "kb_route.py"), mode],
                              capture_output=True, text=True)

    def test_repo_is_in_sync(self):
        r = self.run_route(ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def copy(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        dst = tmp / "ex"
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns("build", "__pycache__"))
        return dst

    def test_bad_doc_fails_check(self):
        dst = self.copy()
        (dst / "docs-repo" / "billing" / "bad.md").write_text(
            "---\nid: billing-bad\ntitle: 壞文件\ndomain: billing\ntype: reference\n---\n內容\n", encoding="utf-8")
        r = self.run_route(dst)
        self.assertEqual(r.returncode, 1)
        self.assertIn("缺少欄位 owner", r.stdout)

    def test_missing_skill_fails_check(self):
        dst = self.copy()
        (dst / "docs-repo" / "billing" / "orphan.md").write_text(
            "---\nid: billing-orphan\ntitle: 孤兒\ndomain: billing\ntype: reference\nowner: o\n"
            "updated: 2026-01-01\naudience: [all]\nskill: no-such-skill\nwhen: 永遠不會\n---\n內容\n",
            encoding="utf-8")
        r = self.run_route(dst)
        self.assertEqual(r.returncode, 1)
        self.assertIn("skill no-such-skill 不在 plugin acme-billing 裡", r.stdout)

    def test_edit_then_build_then_check(self):
        dst = self.copy()
        policy = dst / "docs-repo" / "billing" / "refund-policy.md"
        policy.write_text(policy.read_text(encoding="utf-8").replace("全額", "全額退款"), encoding="utf-8")
        self.assertEqual(self.run_route(dst).returncode, 1)  # 過期
        self.assertEqual(self.run_route(dst, "build").returncode, 0)
        self.assertEqual(self.run_route(dst).returncode, 0)
        synced = dst / "marketplace/plugins/acme-billing/skills/refund-review/references/billing-refund-policy.md"
        self.assertIn("全額退款", synced.read_text(encoding="utf-8"))

    def test_removed_doc_deletes_synced_copy(self):
        dst = self.copy()
        (dst / "docs-repo" / "platform" / "deploy-window.md").unlink()
        self.assertEqual(self.run_route(dst, "build").returncode, 0)
        synced = dst / "marketplace/plugins/acme-platform/skills/deploy-checklist/references/platform-deploy-window.md"
        self.assertFalse(synced.exists())
        skill = (dst / "marketplace/plugins/acme-platform/skills/deploy-checklist/SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("platform-deploy-window", skill)


class ScaleTest(unittest.TestCase):
    def test_thousand_docs(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp)
        make_synthetic.main(tmp, 1000)
        t0 = time.perf_counter()
        index, problems = Index.load(pathlib.Path(tmp))
        load_s = time.perf_counter() - t0
        self.assertEqual(problems, {})
        self.assertEqual(len(index.docs), 1000)
        t0 = time.perf_counter()
        for q in ("退款 發票", "部署 回復", "權限 密碼"):
            self.assertTrue(index.search(q, role="general", limit=5))
        search_ms = (time.perf_counter() - t0) / 3 * 1000
        print(f"\n  1000 份：載入 {load_s:.2f} 秒，每次搜尋約 {search_ms:.0f} ms")


try:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    HAS_MCP = True
except ImportError:
    HAS_MCP = False


@unittest.skipUnless(HAS_MCP, "沒有安裝 mcp 套件")
class McpEndToEndTest(unittest.TestCase):
    def call(self, role, steps):
        async def run():
            params = StdioServerParameters(
                command=sys.executable, args=[str(SERVERS / "docs_search.py")],
                env={**os.environ, "KB_DOCS_DIR": str(DOCS), "KB_ROLE": role})
            async with stdio_client(params) as (r, w):
                async with ClientSession(r, w) as s:
                    await s.initialize()
                    return await steps(s)
        return asyncio.run(run())

    @staticmethod
    def data(result):
        if getattr(result, "structuredContent", None):
            return result.structuredContent
        import json
        return json.loads(result.content[0].text)

    def test_tools_and_role_filter(self):
        async def steps(s):
            tools = sorted(t.name for t in (await s.list_tools()).tools)
            domains = self.data(await s.call_tool("list_domains", {}))
            hits = self.data(await s.call_tool("search", {"query": "退款", "domain": "billing", "limit": 3}))
            denied = self.data(await s.call_tool("get_doc", {"doc_id": "billing-finance-close-process"}))
            ok = self.data(await s.call_tool("get_doc", {"doc_id": "billing-refund-policy", "max_chars": 500}))
            return tools, domains, hits, denied, ok

        tools, domains, hits, denied, ok = self.call("general", steps)
        self.assertEqual(tools, ["get_doc", "list_domains", "search"])
        self.assertEqual(domains["role"], "general")
        self.assertTrue(hits["results"])
        self.assertLessEqual(len(hits["results"]), 3)
        self.assertIn("找不到文件或沒有權限", denied["error"])
        self.assertEqual(ok["id"], "billing-refund-policy")

    def test_finance_role_sees_finance_doc(self):
        async def steps(s):
            return self.data(await s.call_tool("get_doc", {"doc_id": "billing-finance-close-process"}))
        self.assertEqual(self.call("finance", steps)["id"], "billing-finance-close-process")


if __name__ == "__main__":
    unittest.main()
