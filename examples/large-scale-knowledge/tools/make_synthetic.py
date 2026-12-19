#!/usr/bin/env python3
"""產生 N 份假文件，用來測試 1000 份規模下的檢查與搜尋（不要提交產出）。

用法：python3 tools/make_synthetic.py /tmp/kb-synthetic 1000
"""
import pathlib
import random
import sys

DOMAINS = ["billing", "platform", "security", "general", "hr", "legal", "sales", "support"]
TOPICS = ["退款", "發票", "部署", "回復", "權限", "密碼", "合約", "報價", "客訴", "值班", "監控", "備份"]


def main(out: str, n: int, seed: int = 0) -> None:
    rnd = random.Random(seed)
    root = pathlib.Path(out)
    for i in range(n):
        domain = DOMAINS[i % len(DOMAINS)]
        topic = rnd.choice(TOPICS)
        audience = "[all]" if rnd.random() < 0.8 else f"[{rnd.choice(['finance', 'engineering', 'legal'])}]"
        body = " ".join(rnd.choice(TOPICS) for _ in range(rnd.randint(50, 300)))
        path = root / domain / f"doc-{i:04d}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f"---\nid: {domain}-doc-{i:04d}\ntitle: {topic}說明 {i}\ndomain: {domain}\ntype: corpus\n"
            f"owner: {domain}-team\nupdated: 2026-{rnd.randint(1, 12):02d}-01\naudience: {audience}\n---\n"
            f"# {topic}說明 {i}\n\n{body}\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
