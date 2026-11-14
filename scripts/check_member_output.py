#!/usr/bin/env python3
"""Check a member skill's output against its snapshot (issue #5, AC3).

Checks:
  - prediction.json has every required field and the simulation label,
  - every citation (in prediction.json and [bracketed ids] in reasoning.md) is an item in that
    snapshot, published before the cutoff that applies to its type,
  - economy view, preference, expected proposal, and vote each cite at least one item,
  - a "no" vote has a dissent statement with type and lean; dots are present only for SEP meetings.

Usage:
    python3 scripts/check_member_output.py <snapshot-dir> <run-dir>
Prints a JSON summary; exit status 1 if any problem.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

LABEL = "Simulation — not statements by Federal Reserve officials."
REQUIRED = ["member", "snapshot", "economy_view", "policy_preference", "expected_proposal", "vote", "label"]
ID = re.compile(r"\b((?:fed|econ|speech):[A-Za-z0-9:._\-]+)")


PROPOSALS = ("lower_50", "lower_25", "hold", "raise_25", "raise_50")


def proposal_key(p: dict):
    """{'action': 'raise', 'change_bp': 25} -> 'raise_25'; hold -> 'hold'."""
    action, bp = p.get("action"), int(p.get("change_bp") or 0)
    if action == "hold" or bp == 0:
        return "hold" if action in ("hold", "raise", "lower") else None
    key = f"{action}_{abs(bp)}"
    return key if key in PROPOSALS else None


def vote_on(pred: dict, actual_key: str) -> str:
    """D28/D29: the member's vote on the actual proposal, derived from its voting rule."""
    return (pred.get("voting_rule") or {}).get(actual_key, "unclear")


def dissent_probability(pred: dict, actual_key: str):
    """D30: the member's stated probability (0-1) of dissenting on the actual proposal, or None."""
    v = (pred.get("dissent_likelihood") or {}).get(actual_key)
    return None if v is None else float(v) / 100


def check(snapshot_dir: Path, run_dir: Path) -> dict:
    manifest = snap.read_manifest(snapshot_dir)
    items = {i["id"]: i for i in manifest["items"]}
    cutoffs = snap.Cutoffs(fed_communication=datetime.fromisoformat(manifest["cutoffs"]["fed_communication"]),
                           data=datetime.fromisoformat(manifest["cutoffs"]["data"]))
    problems = []
    try:
        pred = json.loads((run_dir / "prediction.json").read_text())
    except Exception as e:
        return {"ok": False, "problems": [f"prediction.json unreadable: {e}"], "citations": []}
    for f in REQUIRED:
        if f not in pred:
            problems.append(f"missing field {f}")
    if pred.get("label") != LABEL:
        problems.append("simulation label missing or altered")

    def cites(section):
        return list((pred.get(section) or {}).get("citations") or [])

    for section in ("economy_view", "policy_preference", "expected_proposal", "vote"):
        if pred.get(section) is not None and not cites(section):
            problems.append(f"{section} has no citations")
    vote = (pred.get("vote") or {}).get("vote")
    ds = pred.get("dissent_statement")
    if vote == "no" and not (ds and ds.get("type") in ("rate", "guidance") and ds.get("lean") in ("hawkish", "dovish")):
        problems.append("a no vote needs a dissent statement with type and lean")
    if vote == "yes" and ds:
        problems.append("dissent statement given with a yes vote")
    rule = pred.get("voting_rule")
    if not isinstance(rule, dict):
        problems.append("voting_rule missing (D29)")
    else:
        bad = [k for k in PROPOSALS if rule.get(k) not in ("yes", "no", "unclear")]
        if bad:
            problems.append(f"voting_rule needs yes/no/unclear for: {', '.join(bad)}")
        if not rule.get("citations"):
            problems.append("voting_rule has no citations")
        exp = proposal_key(pred.get("expected_proposal") or {})
        if exp and rule.get(exp) in ("yes", "no") and vote in ("yes", "no") and rule[exp] != vote:
            problems.append(f"vote '{vote}' on the expected proposal contradicts voting_rule[{exp}] = '{rule[exp]}'")
    lik = pred.get("dissent_likelihood")
    if not isinstance(lik, dict):
        problems.append("dissent_likelihood missing (D30)")
    else:
        for k in PROPOSALS:
            v = lik.get(k)
            if not isinstance(v, (int, float)) or not 0 <= v <= 100:
                problems.append(f"dissent_likelihood[{k}] must be a number from 0 to 100")
            elif isinstance(rule, dict) and ((rule.get(k) == "no" and v <= 50) or (rule.get(k) == "yes" and v >= 50)):
                problems.append(f"dissent_likelihood[{k}] = {v} contradicts voting_rule[{k}] = '{rule.get(k)}'")
    if bool(manifest["meeting"].get("sep")) != bool(pred.get("dots")):
        problems.append("dots must be present exactly when the meeting has an SEP")

    all_cites = set()
    for section in ("economy_view", "policy_preference", "expected_proposal", "vote", "dissent_statement", "voting_rule"):
        all_cites.update(cites(section))
    reasoning = run_dir / "reasoning.md"
    if reasoning.exists():
        text = reasoning.read_text()
        all_cites.update(ID.findall(text))
        if LABEL not in text:
            problems.append("reasoning.md lacks the simulation label")
    else:
        problems.append("reasoning.md missing")
    for c in sorted(all_cites):
        c = c.rstrip(".,;)")
        if c not in items:
            problems.append(f"cites {c}, which is not in this snapshot")
            continue
        it = items[c]
        if snap.parse_published(it["published_at"]) >= cutoffs.for_type(it["type"]):
            problems.append(f"cites {c}, published after its cutoff")
    return {"ok": not problems, "problems": problems, "citations": sorted(c.rstrip(".,;)") for c in all_cites)}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print(__doc__)
        return 2
    result = check(Path(argv[0]), Path(argv[1]))
    print(json.dumps(result, indent=1))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
