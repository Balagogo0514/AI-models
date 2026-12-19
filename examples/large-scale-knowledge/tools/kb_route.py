#!/usr/bin/env python3
"""文件 repo → plugin 的路由腳本（給 CI 用）。

文件 repo 是唯一來源。這支腳本依每份文件的 frontmatter：
  - 檢查欄位（缺欄位、id 重複、指定的 skill 不存在）
  - reference／template：同步到對應 skill 的 references/、templates/，並產生 SKILL.md 的參考資料表
  - rule：不進 plugin，彙整成 build/managed-rules.md，交給 IT 放進 managed CLAUDE.md 或各專案 rules
  - corpus：不進 plugin，只由 MCP 檢索服務索引
  - 產生 acme-core 的知識導覽表

用法：
  python3 tools/kb_route.py check    # CI：欄位有錯或產生的檔案過期就失敗
  python3 tools/kb_route.py build    # 寫入產生的檔案
  python3 tools/kb_route.py report   # 印出分類統計與每位使用者常駐的 skill 數
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "kb_config.json").read_text(encoding="utf-8"))
ROOT = (HERE / CONFIG["root"]).resolve()
DOCS = ROOT / CONFIG["docs_dir"]
PLUGINS = ROOT / CONFIG["plugins_dir"]
BUILD = ROOT / "build"

sys.path.insert(0, str(PLUGINS / "acme-core" / "servers"))
from docs_index import Index, parse_frontmatter  # noqa: E402

GEN_MARK = "<!-- 由 tools/kb_route.py 從文件 repo 同步，不要手動修改 -->"
SUBDIR = {"reference": "references", "template": "templates"}


def skill_dir(plugin: str, skill: str) -> pathlib.Path:
    return PLUGINS / plugin / "skills" / skill


def list_skills(plugin: str) -> list[tuple[str, bool]]:
    """回傳 (skill 名稱, 是否只能手動叫用)。"""
    out = []
    for f in sorted((PLUGINS / plugin / "skills").glob("*/SKILL.md")):
        meta, _ = parse_frontmatter(f.read_text(encoding="utf-8"))
        out.append((meta.get("name", f.parent.name), meta.get("disable-model-invocation") == "true"))
    return out


def replace_block(text: str, name: str, body: str) -> str:
    start, end = f"<!-- kb:{name}:start -->", f"<!-- kb:{name}:end -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise ValueError(f"找不到標記 {start}")
    return pattern.sub(lambda _: f"{start}\n{body}{end}", text)


def plan(index: Index) -> tuple[dict[pathlib.Path, str], list[str], list[str]]:
    """計算所有要產生的檔案內容；回傳 (路徑→內容, 錯誤, 警告)。"""
    files: dict[pathlib.Path, str] = {}
    errors: list[str] = []
    warnings: list[str] = []
    domains = CONFIG["domains"]
    today = dt.date.fromisoformat(CONFIG.get("today") or dt.date.today().isoformat())

    attached: dict[tuple[str, str], list] = defaultdict(list)
    rules = []
    for d in sorted(index.docs.values(), key=lambda x: x.id):
        m = d.meta
        rel = d.path.relative_to(DOCS)
        if m["domain"] not in domains:
            errors.append(f"{rel}: domain {m['domain']} 沒有對應的 plugin（kb_config.json）")
            continue
        age = (today - dt.date.fromisoformat(m["updated"])).days
        if age > CONFIG["stale_days"]:
            warnings.append(f"{rel}: {age} 天沒更新（owner：{m['owner']}）")
        if m["type"] == "rule":
            rules.append(d)
        elif m["type"] in SUBDIR:
            plugin = domains[m["domain"]]
            if not (skill_dir(plugin, m["skill"]) / "SKILL.md").exists():
                errors.append(f"{rel}: skill {m['skill']} 不在 plugin {plugin} 裡")
                continue
            attached[(plugin, m["skill"])].append(d)

    # 1) 同步參考資料與模板，產生 SKILL.md 的參考資料表
    for (plugin, skill), docs in sorted(attached.items()):
        sdir = skill_dir(plugin, skill)
        rows = ["| 檔案 | 內容 | 什麼時候讀 | 更新日期 |", "|---|---|---|---|"]
        for d in docs:
            sub = SUBDIR[d.meta["type"]]
            target = sdir / sub / f"{d.id}.md"
            header = (f"{GEN_MARK}\n<!-- 來源：{d.path.relative_to(DOCS)}；id：{d.id}；"
                      f"owner：{d.meta['owner']}；更新：{d.meta['updated']} -->\n")
            files[target] = header + d.body.lstrip("\n")
            rows.append(f"| `{sub}/{d.id}.md` | {d.meta['title']} | {d.meta['when']} | {d.meta['updated']} |")
        skill_md = sdir / "SKILL.md"
        files[skill_md] = replace_block(skill_md.read_text(encoding="utf-8"), "references", "\n".join(rows) + "\n")

    # 沒有任何參考資料的 skill，表格清空
    for skill_md in PLUGINS.glob("*/skills/*/SKILL.md"):
        text = skill_md.read_text(encoding="utf-8")
        if skill_md not in files and "<!-- kb:references:start -->" in text:
            files[skill_md] = replace_block(text, "references", "")

    # 2) 知識導覽表
    by_domain: dict[str, Counter] = defaultdict(Counter)
    for d in index.docs.values():
        by_domain[d.meta["domain"]][d.meta["type"]] += 1
    rows = ["| 領域 | 用哪個 plugin 的 skill | 其他文件 |", "|---|---|---|"]
    for domain, plugin in sorted(domains.items()):
        if plugin == CONFIG["core_plugin"]:
            skills = "（沒有專屬 skill）"
        else:
            names = [f"`/{plugin}:{s}`" + ("（手動）" if manual else "") for s, manual in list_skills(plugin)]
            skills = "、".join(names) or "（沒有 skill）"
        c = by_domain.get(domain, Counter())
        rows.append(f"| {domain} | {skills} | `search` 加 `domain: {domain}`（{c['corpus']} 份 corpus）|")
    nav = PLUGINS / CONFIG["core_plugin"] / "skills" / CONFIG["navigator_skill"] / "SKILL.md"
    files[nav] = replace_block(files.get(nav) or nav.read_text(encoding="utf-8"), "navigator", "\n".join(rows) + "\n")

    # 3) 規定類彙整給 IT（不進 plugin）
    lines = ["# 規定類文件彙整（由 tools/kb_route.py 產生）", "",
             "這些是 type: rule 的文件。plugin 根目錄的 CLAUDE.md 不會載入，請由 IT 放進 managed CLAUDE.md，"
             "或放進各專案的 CLAUDE.md、.claude/rules/。", ""]
    for d in rules:
        lines += [f"## {d.meta['title']}（{d.id}，{d.meta['owner']}，{d.meta['updated']}）", "", d.body.strip(), ""]
    files[BUILD / "managed-rules.md"] = "\n".join(lines)

    # 4) 過期的同步檔（文件被刪或改掛別的 skill）
    for sub in SUBDIR.values():
        for f in PLUGINS.glob(f"*/skills/*/{sub}/*.md"):
            if f not in files and f.read_text(encoding="utf-8").startswith(GEN_MARK):
                files[f] = ""  # 空字串代表要刪除
    return files, errors, warnings


def report(index: Index, problems: dict) -> None:
    types = Counter(d.meta["type"] for d in index.docs.values())
    print(f"文件：{len(index.docs)} 份通過檢查，{len(problems)} 份有錯")
    dest = {"rule": "managed CLAUDE.md／專案 rules", "reference": "skill 的 references/",
            "template": "skill 的 templates/", "corpus": "MCP 檢索服務"}
    for t in ("rule", "reference", "template", "corpus"):
        print(f"  {t:<10} {types[t]:>5} 份 → {dest[t]}")
    print("所有文件都進 MCP 索引（依 audience 過濾），skill 的參考資料是「常用的那一小部分」的本機複本。")
    print()
    total_auto = 0
    print("plugin 與 skill：")
    for plugin in sorted(set(CONFIG["domains"].values())):
        skills = list_skills(plugin)
        auto = sum(1 for _, manual in skills if not manual)
        total_auto += auto
        print(f"  {plugin:<14} {len(skills):>3} 個 skill（自動 {auto}、手動 {len(skills) - auto}）")
    core_auto = sum(1 for _, manual in list_skills(CONFIG["core_plugin"]) if not manual)
    domain_auto = [sum(1 for _, m in list_skills(p) if not m)
                   for p in set(CONFIG["domains"].values()) if p != CONFIG["core_plugin"]]
    print(f"全部啟用時，常駐描述的 skill：{total_auto} 個")
    if domain_auto:
        print(f"只啟用 core 加一個領域時：{core_auto} 到 {core_auto + max(domain_auto)} 個")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["check", "build", "report"])
    args = ap.parse_args()

    index, problems = Index.load(DOCS)
    for path, errs in problems.items():
        for e in errs:
            print(f"錯誤 {path.relative_to(DOCS)}: {e}")
    if args.mode == "report":
        report(index, problems)
        return 1 if problems else 0

    files, errors, warnings = plan(index)
    for e in errors:
        print(f"錯誤 {e}")
    for w in warnings:
        print(f"警告 {w}")
    if problems or errors:
        return 1

    stale = []
    for path, content in sorted(files.items()):
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if path.parent == BUILD and args.mode == "check":
            continue  # build/ 是產出物，不進 git，不檢查
        if content == "" and current is not None:
            stale.append(path)
            if args.mode == "build":
                path.unlink()
        elif content and current != content:
            stale.append(path)
            if args.mode == "build":
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    for p in stale:
        verb = "已更新" if args.mode == "build" else "需要更新"
        print(f"{verb} {p.relative_to(ROOT)}")
    if args.mode == "check" and stale:
        print("產生的檔案和文件 repo 不一致，請執行 python3 tools/kb_route.py build")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
