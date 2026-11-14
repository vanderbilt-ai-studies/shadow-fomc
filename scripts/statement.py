#!/usr/bin/env python3
"""Statement writer support (issue #8): packet, checks, diff, and scoring against the real statement.

Usage:
    python3 scripts/statement.py packet <snapshot> <decision.json> <out-file>
    python3 scripts/statement.py check  <snapshot> <decision.json> <out-dir>   # writes statement.diff
    python3 scripts/statement.py score  <snapshot> <out-dir>                    # vs. the actual statement (D3)

decision.json: {"proposal_key": "raise_25", "target_range": [3.75, 4.0], "vote_for": 12, "vote_against": 0,
                "dissents": [{"name": "...", "preferred": "raise the target range by 1/4 percentage point"}],
                "statement_guidance": "..."}
"""

from __future__ import annotations

import difflib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import snapshot as snap  # noqa: E402

LABEL = cmo.LABEL


def sentences(text: str):
    text = re.sub(r"[*_]*\s*" + re.escape(LABEL) + r"\s*[*_]*", " ", text)  # label, even in bold or italics
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\b([A-Z])\. (?=[A-Z])", r"\1<INITIAL> ", text)  # don't split at initials ("Beth M. Hammack")
    parts = re.split(r"(?<=[.:])\s+(?=[A-Z])", text)
    return [s.replace("<INITIAL>", ".").strip() for s in parts if s.strip()]


def fed_rate(x: float) -> str:
    """3.75 -> '3-3/4', 4.0 -> '4', 3.5 -> '3-1/2'."""
    f = Fraction(x).limit_denominator(8)
    whole, frac = divmod(f.numerator, f.denominator)
    return str(whole) if frac == 0 else f"{whole}-{Fraction(frac, f.denominator)}"


def previous_statement(snapshot: str) -> tuple:
    m = snap.read_manifest(snap.SNAPSHOTS_DIR / snapshot)
    it = next(i for i in m["items"] if i["type"] == "statement")
    return it["id"], (snap.SNAPSHOTS_DIR / snapshot / it["path"]).read_text()


def packet(snapshot: str, decision: dict) -> str:
    skill = re.sub(r"^---\n.*?\n---\n", "", (snap.REPO_ROOT / "profiles" / "_statement-writer.md").read_text(), flags=re.S)
    sid, prev = previous_statement(snapshot)
    lo, hi = decision["target_range"]
    ds = decision.get("dissents") or []
    dec = [f"- Proposal: {decision['proposal_key']} → target range {fed_rate(lo)} to {fed_rate(hi)} percent",
           f"- Vote: {decision['vote_for']} – {decision['vote_against']}",
           "- Dissenters: " + ("; ".join(f"{d['name']} (preferred: {d['preferred']})" for d in ds) if ds else "none"),
           f"- Chair's statement guidance: {decision.get('statement_guidance') or 'none given'}"]
    brief = (snap.REPO_ROOT / "data" / "digests" / snapshot / "briefing.md").read_text()
    return "\n\n".join([f"# STATEMENT PACKET — snapshot `{snapshot}`", skill.strip(),
                        f"## Previous statement [{sid}]\n\n{prev.strip()}", "## Decision\n\n" + "\n".join(dec),
                        brief.strip()]) + "\n"


def check(snapshot: str, decision: dict, out: Path) -> list:
    _, prev = previous_statement(snapshot)
    new_text = (out / "statement.md").read_text()
    problems = []
    if LABEL not in new_text:
        problems.append("simulation label missing")
    new = sentences(new_text)
    old = sentences(prev)
    diff = "\n".join(difflib.unified_diff([s + "\n" for s in old], [s + "\n" for s in new], "previous", "new", lineterm=""))
    (out / "statement.diff").write_text(diff + "\n")
    lo, hi = decision["target_range"]
    rng = f"{fed_rate(lo)} to {fed_rate(hi)} percent"
    norm = re.sub(r"\s+", " ", new_text.replace("‑", "-"))
    if rng not in norm:
        problems.append(f"target range '{rng}' not stated")
    if not re.search(rf"by a {decision['vote_for']}\s*[–-]\s*{decision['vote_against']} vote", norm) and decision["vote_against"]:
        problems.append(f"vote '{decision['vote_for']} – {decision['vote_against']}' not stated")
    for d in decision.get("dissents") or []:
        if d["name"] not in norm:
            problems.append(f"dissenter {d['name']} not named")
    if not decision.get("dissents") and re.search(r"Voting against", norm):
        problems.append("dissent paragraph present but nobody dissented")
    kept = sum(1 for s in new if s in old)
    return problems + [f"INFO: {kept} of {len(new)} sentences kept word for word from the previous statement"]


def score(snapshot: str, out: Path) -> dict:
    """D3: did it change the same sentences the Fed changed? Plus word similarity vs. copy-last baseline."""
    meetings = snap.load_meetings()
    end = meetings[snapshot]["meeting_end"]
    actual_text = None
    for d in sorted(snap.SNAPSHOTS_DIR.iterdir()):
        f = d / "items" / "fed_records" / f"statement-{end}.md"
        if f.exists():
            actual_text = f.read_text()
            break
    if actual_text is None:
        raise SystemExit(f"actual statement for {end} not in any later snapshot yet")
    _, prev = previous_statement(snapshot)
    old, new, act = sentences(prev), sentences((out / "statement.md").read_text()), sentences(actual_text)
    fed_changed = {i for i, s in enumerate(old) if s not in act}
    sim_changed = {i for i, s in enumerate(old) if s not in new}
    tp = len(fed_changed & sim_changed)
    words = lambda xs: " ".join(xs).split()  # noqa: E731
    sim = difflib.SequenceMatcher(None, words(new), words(act)).ratio()
    base = difflib.SequenceMatcher(None, words(old), words(act)).ratio()
    return {"previous_sentences": len(old), "fed_changed": sorted(fed_changed), "sim_changed": sorted(sim_changed),
            "changed_precision": round(tp / len(sim_changed), 2) if sim_changed else None,
            "changed_recall": round(tp / len(fed_changed), 2) if fed_changed else None,
            "word_similarity": round(sim, 3), "copy_last_baseline_similarity": round(base, 3),
            "beats_copy_last": sim > base}


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "packet" and len(sys.argv) == 5:
        text = packet(sys.argv[2], json.loads(Path(sys.argv[3]).read_text()))
        Path(sys.argv[4]).write_text(text)
        print(f"{sys.argv[4]}: ≈ {len(text) // 4:,} tokens")
    elif cmd == "check" and len(sys.argv) == 5:
        res = check(sys.argv[2], json.loads(Path(sys.argv[3]).read_text()), Path(sys.argv[4]))
        print("\n".join(res))
        sys.exit(1 if any(not r.startswith("INFO") for r in res) else 0)
    elif cmd == "score" and len(sys.argv) == 4:
        print(json.dumps(score(sys.argv[2], Path(sys.argv[3])), indent=1))
    else:
        print(__doc__)
        sys.exit(2)
