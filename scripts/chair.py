#!/usr/bin/env python3
"""Chair step (D32): build the chair packet from first-round member outputs, check and score the proposal.

Usage:
    python3 scripts/chair.py packet <snapshot> <runs.json> <out-file>
        runs.json maps each voter's surname to the folder holding their first-round prediction.json
    python3 scripts/chair.py check <snapshot> <runs.json> <proposal-dir>
    python3 scripts/chair.py score <snapshot> <proposal-dir>

A member output without dissent likelihoods (written before D30) gets likelihoods derived from its rule
(yes 10, unclear 50, no 90), marked as derived in the packet.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Dict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import score_member_runs as smr  # noqa: E402
import snapshot as snap  # noqa: E402

DERIVED = {"yes": 10, "unclear": 50, "no": 90}


def load_round(runs_file: Path) -> Dict[str, dict]:
    runs = json.loads(runs_file.read_text())
    out = {}
    for surname, folder in runs.items():
        p = json.loads((Path(folder) / "prediction.json").read_text())
        rule = p.get("voting_rule") or {}
        lik = p.get("dissent_likelihood")
        derived = lik is None
        if derived:
            lik = {k: DERIVED.get(rule.get(k), 50) for k in cmo.PROPOSALS}
        out[p["member"]] = {"pred": p, "rule": rule, "lik": lik, "derived": derived, "folder": folder}
    return out


def tally(first: Dict[str, dict]) -> Dict[str, dict]:
    t = {}
    for k in cmo.PROPOSALS:
        votes = [m["rule"].get(k, "unclear") for m in first.values()]
        exp = sum(m["lik"][k] for m in first.values()) / 100
        t[k] = {"yes": votes.count("yes"), "no": votes.count("no"), "unclear": votes.count("unclear"),
                "expected_dissents": round(exp, 2),
                "likely_dissenters": sorted(n.split()[-1] for n, m in first.items()
                                            if m["rule"].get(k) == "no" or m["lik"][k] > 50)}
    return t


def build_packet(snapshot: str, runs_file: Path) -> str:
    d = snap.SNAPSHOTS_DIR / snapshot
    roster = json.loads((d / "items" / "fed_records" / "roster.json").read_text())
    chair = roster["chair"]
    first = load_round(runs_file)
    missing = [v for v in roster["voters"] if v not in first]
    if missing:
        raise SystemExit(f"first round is missing: {', '.join(missing)}")
    profile = (snap.REPO_ROOT / "profiles" / f"{chair.split()[-1].lower()}.md").read_text()
    profile = re.sub(r"^---\n.*?\n---\n", "", profile, flags=re.S)
    role = (snap.REPO_ROOT / "profiles" / "_chair-role.md").read_text()
    t = tally(first)
    L = [f"# CHAIR PACKET — snapshot `{snapshot}` — Chair {chair}", "", role.strip(), "",
         "## Support tally from the first round (computed from voting rules)", "",
         "| Proposal | Yes | No | Unclear | Expected dissents | Likely dissenters |", "| --- | --- | --- | --- | --- | --- |"]
    for k, v in t.items():
        L.append(f"| {k} | {v['yes']} | {v['no']} | {v['unclear']} | {v['expected_dissents']} | {', '.join(v['likely_dissenters']) or '—'} |")
    L += ["", f"Voters: {len(roster['voters'])}. Likelihoods marked *derived* came from a member output written before D30.", "",
          "## First-round outputs", ""]
    for name in roster["voters"]:
        m = first[name]
        p = m["pred"]
        pref = p.get("policy_preference") or {}
        reasons = (m["rule"].get("reasons") or {})
        L += [f"### {name}",
              f"- Preferred: {pref.get('action')} {pref.get('change_bp', 0)} bp — {str(pref.get('reasons', ''))[:400]}",
              "- Rule: " + ", ".join(f"{k} {m['rule'].get(k, '?')}" for k in cmo.PROPOSALS)
              + (" (likelihoods *derived*)" if m["derived"] else ""),
              "- Dissent likelihood %: " + ", ".join(f"{k} {m['lik'][k]}" for k in cmo.PROPOSALS),
              "- Rule reasons: " + "; ".join(f"{k}: {str(v)[:160]}" for k, v in reasons.items() if k in cmo.PROPOSALS),
              f"- Guidance conditions: {m['rule'].get('guidance_conditions')}",
              f"- Evidence note: {str(p.get('evidence_note') or '')[:200]}", ""]
    L += ["## The Chair's personal profile (background only; D32)", "", profile.strip(), "",
          (snap.REPO_ROOT / "data" / "digests" / snapshot / "briefing.md").read_text().strip()]
    return "\n".join(L) + "\n"


def check(snapshot: str, runs_file: Path, prop_dir: Path) -> list:
    d = snap.SNAPSHOTS_DIR / snapshot
    roster = json.loads((d / "items" / "fed_records" / "roster.json").read_text())
    first = load_round(runs_file)
    p = json.loads((prop_dir / "proposal.json").read_text())
    problems = []
    key = p.get("proposal_key")
    if key not in cmo.PROPOSALS:
        problems.append(f"proposal_key {key!r} is not a candidate proposal")
        return problems
    ev = p.get("expected_vote") or {}
    if ev.get("for", 0) + ev.get("against", 0) != len(roster["voters"]):
        problems.append(f"expected_vote adds to {ev.get('for', 0) + ev.get('against', 0)}, not {len(roster['voters'])} voters")
    named = {x.get("member") for x in p.get("expected_dissenters") or []}
    if not named <= set(roster["voters"]):
        problems.append(f"expected dissenters not on the roster: {sorted(named - set(roster['voters']))}")
    must = {n for n, m in first.items() if m["rule"].get(key) == "no" or m["lik"][key] > 50}
    if must - named:
        problems.append(f"members whose rule or likelihood implies dissent are not listed: {sorted(must - named)}")
    if ev.get("against") != len(named):
        problems.append(f"expected_vote against ({ev.get('against')}) != listed dissenters ({len(named)})")
    if p.get("label") != cmo.LABEL:
        problems.append("simulation label missing or altered")
    items = {i["id"] for i in snap.read_manifest(d)["items"]}
    bad = [c for c in p.get("citations") or [] if c not in items]
    if bad:
        problems.append(f"citations not in the snapshot: {bad}")
    return problems


def score(snapshot: str, prop_dir: Path) -> dict:
    meetings = snap.load_meetings()
    rec = smr.actual(meetings[snapshot]["meeting_end"])
    p = json.loads((prop_dir / "proposal.json").read_text())
    act = smr.key_for(rec["change"])
    actual_dissenters = {x["name"] for x in rec["dissents"]}
    named = {x["member"] for x in p.get("expected_dissenters") or []}
    return {"snapshot": snapshot, "proposed": p["proposal_key"], "actual": act, "proposal_ok": p["proposal_key"] == act,
            "expected_vote": f"{p['expected_vote']['for']}-{p['expected_vote']['against']}",
            "actual_vote": f"{rec['vote_for']}-{rec['vote_against']}",
            "expected_dissenters": sorted(named), "actual_dissenters": sorted(actual_dissenters),
            "dissenters_right": sorted(named & actual_dissenters), "false_dissenters": sorted(named - actual_dissenters),
            "missed_dissenters": sorted(actual_dissenters - named),
            "close_call": p.get("close_call"), "chair_view_used": p.get("chair_view_used")}


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "packet" and len(sys.argv) == 5:
        text = build_packet(sys.argv[2], Path(sys.argv[3]))
        Path(sys.argv[4]).write_text(text)
        print(f"{sys.argv[4]}: ≈ {len(text) // 4:,} tokens")
    elif cmd == "check" and len(sys.argv) == 5:
        probs = check(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]))
        print("PASS" if not probs else "\n".join(f"FAIL: {x}" for x in probs))
        sys.exit(1 if probs else 0)
    elif cmd == "score" and len(sys.argv) == 4:
        print(json.dumps(score(sys.argv[2], Path(sys.argv[3])), indent=1))
    else:
        print(__doc__)
        sys.exit(2)
