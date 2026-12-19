"""文件索引：解析 frontmatter、檢查欄位、BM25 搜尋、依角色過濾。

只用標準函式庫，供 MCP server（docs_search.py）與 CI 腳本（tools/kb_route.py）共用。
這是示範用的簡化實作：正式環境請換成專門的檢索服務（全文索引或向量索引）。
"""
from __future__ import annotations

import math
import pathlib
import re
from collections import Counter
from dataclasses import dataclass, field

TYPES = {"rule", "reference", "template", "corpus"}  # 流程步驟直接寫成 SKILL.md，不放文件 repo
REQUIRED = ("id", "title", "domain", "type", "owner", "updated", "audience")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


@dataclass
class Doc:
    path: pathlib.Path
    meta: dict
    body: str
    tokens: Counter = field(default_factory=Counter)
    length: int = 0

    @property
    def id(self) -> str:
        return self.meta["id"]

    @property
    def audience(self) -> list[str]:
        return self.meta.get("audience") or []


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """解析最簡單的 YAML frontmatter：`key: value` 與 `key: [a, b]`。"""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    meta: dict = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            continue
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            meta[key.strip()] = [v.strip() for v in value[1:-1].split(",") if v.strip()]
        else:
            meta[key.strip()] = value
    return meta, text[end + 5:]


def lint(meta: dict) -> list[str]:
    """回傳欄位錯誤；空清單代表通過。"""
    errors = [f"缺少欄位 {k}" for k in REQUIRED if not meta.get(k)]
    if meta.get("id") and not ID_RE.match(meta["id"]):
        errors.append("id 要用小寫 kebab-case")
    if meta.get("type") and meta["type"] not in TYPES:
        errors.append(f"type 必須是 {sorted(TYPES)} 之一")
    if meta.get("updated") and not DATE_RE.match(meta["updated"]):
        errors.append("updated 要用 YYYY-MM-DD")
    if meta.get("audience") and not isinstance(meta["audience"], list):
        errors.append("audience 要用清單，例如 [all] 或 [finance, engineering]")
    if meta.get("type") in {"reference", "template"}:
        if not meta.get("skill"):
            errors.append(f"type 為 {meta['type']} 時要指定 skill；不屬於任何 skill 的請改成 corpus")
        if not meta.get("when"):
            errors.append("掛到 skill 的文件要寫 when（什麼時候讀）")
    return errors


_CJK = re.compile(r"[\u3400-\u9fff]+")
_WORD = re.compile(r"[a-z0-9_]+")


def tokenize(text: str) -> list[str]:
    """英數字切成單字；中文切成相鄰兩字（bigram），單字的中文詞保留原字。"""
    text = text.lower()
    tokens = _WORD.findall(text)
    for run in _CJK.findall(text):
        if len(run) == 1:
            tokens.append(run)
        else:
            tokens.extend(run[i:i + 2] for i in range(len(run) - 1))
    return tokens


def allowed(doc: Doc, role: str) -> bool:
    return "all" in doc.audience or role in doc.audience


class Index:
    """BM25 索引。搜尋與取文都要帶 role，過濾在這裡做，不交給模型。"""

    def __init__(self, docs: list[Doc]):
        self.docs = {d.id: d for d in docs}
        df: Counter = Counter()
        for d in docs:
            d.tokens = Counter(tokenize(d.meta["title"] + " " + d.meta["title"] + " " + d.body))
            d.length = sum(d.tokens.values())
            df.update(d.tokens.keys())
        n = max(len(docs), 1)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}
        self.avg = sum(d.length for d in docs) / n if docs else 0

    @classmethod
    def load(cls, root: pathlib.Path) -> tuple["Index", dict[pathlib.Path, list[str]]]:
        """讀取 root 底下所有 .md；欄位有錯的文件不進索引，錯誤另外回傳。"""
        docs, problems, seen = [], {}, set()
        for path in sorted(root.rglob("*.md")):
            meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
            errors = lint(meta)
            if meta.get("id") in seen:
                errors.append(f"id 重複：{meta['id']}")
            if errors:
                problems[path] = errors
                continue
            seen.add(meta["id"])
            docs.append(Doc(path, meta, body))
        return cls(docs), problems

    def search(self, query: str, role: str, domain: str | None = None, limit: int = 5) -> list[tuple[float, Doc]]:
        terms = tokenize(query)
        k1, b = 1.5, 0.75
        scored = []
        for d in self.docs.values():
            if not allowed(d, role) or (domain and d.meta["domain"] != domain):
                continue
            score = 0.0
            for t in terms:
                f = d.tokens.get(t, 0)
                if f:
                    score += self.idf[t] * f * (k1 + 1) / (f + k1 * (1 - b + b * d.length / (self.avg or 1)))
            if score > 0:
                scored.append((score, d))
        scored.sort(key=lambda x: (-x[0], x[1].id))
        return scored[:limit]

    def domains(self, role: str) -> dict[str, int]:
        return dict(sorted(Counter(d.meta["domain"] for d in self.docs.values() if allowed(d, role)).items()))

    def get(self, doc_id: str, role: str) -> Doc | None:
        d = self.docs.get(doc_id)
        return d if d and allowed(d, role) else None


def snippet(body: str, query: str, width: int = 160) -> str:
    """找第一個出現的查詢詞，取前後文；找不到就取開頭。"""
    flat = " ".join(body.split())
    pos = -1
    for t in tokenize(query):
        pos = flat.lower().find(t)
        if pos >= 0:
            break
    start = max(pos - width // 3, 0) if pos >= 0 else 0
    text = flat[start:start + width]
    return ("…" if start else "") + text + ("…" if start + width < len(flat) else "")
