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


def check_stance_coverage(ctx: Context) -> List[Result]:
    """D27: each member's strongest stance sentences (from their full items) appear in their digest;
    the briefing carries the minutes' policy discussion and the Chair's latest conclusions."""
    import build_digests as bd
    import stance
    folder = snap.REPO_ROOT / "data" / "digests" / ctx.name
    if not (folder / "briefing.md").exists():
        return []
    items = ctx.manifest.get("items", [])
    roster = next((i for i in items if i["type"] == "roster"), None)
    if roster is None:
        return []
    import json
    r = json.loads((ctx.dir / roster["path"]).read_text())
    missing = []
    for member in r["voters"]:
        digest = folder / f"{bd.slug(member)}.md"
        if not digest.exists():
            missing.append(f"{member}: no digest")
            continue
        dtext = _norm(digest.read_text())
        sents = []
        for i in bd.member_items(items, member):
            text = (ctx.dir / i["path"]).read_text()
            if i["type"] == "press_conference":
                text = bd.chair_answers(text, member.split()[-1])
            sents += stance.strongest(bd.sentences(bd.body_of(text)), 3)
        top = sorted(sents, key=lambda s: -stance.score(s))[:5]
        lost = [s for s in top if _norm(s) not in dtext]
        if lost:
            missing.append(f"{member.split()[-1]}: {len(lost)} of top {len(top)} missing, e.g. \"{lost[0][:70]}\"")
    btext = _norm((folder / "briefing.md").read_text())
    mins = next((i for i in items if i["type"] == "minutes"), None)
    if mins:
        m = (ctx.dir / mins["path"]).read_text()
        a, z = m.find("In their consideration of monetary policy"), m.find("Committee Policy Actions")
        lost = [s for s in bd.sentences(m[a:z]) if _norm(s) not in btext] if a >= 0 and z > a else ["policy section not found"]
        if lost:
            missing.append(f"briefing: {len(lost)} minutes policy-discussion sentences missing")
    # D28: every market-expectations sentence the builder would select must be in the briefing.
    getter = lambda it: (ctx.dir / it["path"]).read_text()  # noqa: E731
    want = bd.market_expectations(ctx.dir, items, getter, r)
    lost_mkt = [w for w in want if _norm(w.split('"')[1]) not in btext]
    if lost_mkt:
        missing.append(f"briefing: {len(lost_mkt)} market-expectations sentences missing")
    chair = r.get("chair")
    if chair:
        for i in bd.member_items(items, chair)[:2]:
            raw = (ctx.dir / i["path"]).read_text()
            src = bd.chair_opening(raw, chair.split()[-1]) if i["type"] == "press_conference" else bd.body_of(raw)
            lost = [s for s in stance.conclusion(bd.sentences(src), bd.CONCLUSION_SENTENCES) if _norm(s) not in btext]
            if lost:
                missing.append(f"briefing: conclusion of {i['id']} missing")
    return [Result("Digests: strongest stance sentences, Chair conclusions, minutes policy discussion, market expectations included (D27, D28)",
                   FAIL if missing else PASS, "; ".join(missing[:5]) or f"{len(r['voters'])} members covered")]


CHECKS = [check_digest_quotes, check_stale_members, check_stance_coverage]
