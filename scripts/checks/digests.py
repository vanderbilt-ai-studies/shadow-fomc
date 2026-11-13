"""Checks for briefings and member digests built by build_digests.py (D25).

Every quoted sentence must appear word for word in the snapshot item it cites, and every cited
id must exist in the snapshot. Members whose newest own item is more than a month before the
cutoff are listed (template fix, issue #5).
"""

from __future__ import annotations

import re
from typing import List

from verify_snapshot import FAIL, INFO, PASS, Context, Result, snap

QUOTE = re.compile(r'"(.+?)" \[((?:fed|econ|speech):[^\]\s]+)\]')


def _norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(s.split())


def check_digest_quotes(ctx: Context) -> List[Result]:
    folder = snap.REPO_ROOT / "data" / "digests" / ctx.name
    files = sorted(folder.glob("*.md")) if folder.exists() else []
    if not files:
        return []
    items = {i["id"]: i for i in ctx.manifest.get("items", [])}
    texts = {}
    problems, n = [], 0
    for f in files:
        for line in f.read_text().splitlines():
            for q, item_id in QUOTE.findall(line):
                n += 1
                if item_id not in items:
                    problems.append(f"{f.name}: cites {item_id}, not in the snapshot")
                    continue
                if item_id not in texts:
                    texts[item_id] = _norm((ctx.dir / items[item_id]["path"]).read_text())
                if _norm(q) not in texts[item_id]:
                    problems.append(f'{f.name}: "{q[:60]}" not found word for word in {item_id}')
    return [Result("Digests: every quote appears word for word in its cited item (D25)", FAIL if problems else PASS,
                   "; ".join(problems[:5]) or f"{n} quotes in {len(files)} files")]


def check_stale_members(ctx: Context) -> List[Result]:
    folder = snap.REPO_ROOT / "data" / "digests" / ctx.name
    if not folder.exists():
        return []
    stale = []
    for f in sorted(folder.glob("*.md")):
        m = re.search(r"Newest own item: (\S+) \((\d+) days before.*?STALE", f.read_text())
        if m:
            stale.append(f"{f.stem} ({m.group(1)}, {m.group(2)} days)")
    if not stale:
        return []
    return [Result("Digests: members whose newest item is more than a month before the cutoff", INFO, ", ".join(stale))]


CHECKS = [check_digest_quotes, check_stale_members]
