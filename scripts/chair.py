#!/usr/bin/env python3
"""Chair step (D32): build the chair packet from first-round member outputs, check and score the proposal.

Usage:
    python3 scripts/chair.py packet <snapshot> <runs.json> <out-file>
        runs.json maps each voter's surname to the folder holding their first-round prediction.json
    python3 scripts/chair.py decide <snapshot> <runs.json> <out-dir>   # D33 official + D32 comparison (no model call)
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


def current_range(snapshot: str) -> list:
    recs = sorted((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records").glob("vote-record-*.json"))
    return json.loads(recs[-1].read_text())["target_range"]


def apply(key: str, rng: list) -> dict:
    bp = 0 if key == "hold" else int(key.split("_")[1]) * (1 if key.startswith("raise") else -1)
    return {"action": key.split("_")[0], "change_bp": abs(bp), "target_range": [rng[0] + bp / 100, rng[1] + bp / 100]}


def expected(first: Dict[str, dict], key: str) -> dict:
    dissenters = sorted(((n, m["lik"][key]) for n, m in first.items()
                         if m["rule"].get(key) == "no" or m["lik"][key] > 50), key=lambda x: -x[1])
    unclear = sorted(n for n, m in first.items() if m["rule"].get(key) == "unclear" and m["lik"][key] <= 50)
    return {"expected_vote": {"for": len(first) - len(dissenters), "against": len(dissenters)},
            "expected_dissenters": [{"member": n, "likelihood": l} for n, l in dissenters],
            "unclear_members": unclear, "expected_dissents_sum": round(sum(m["lik"][key] for m in first.values()) / 100, 2)}


def rule_d33(first: Dict[str, dict], chair_name: str) -> dict:
    """D33 (primary): the option preferred by a majority of first-round preferred policies (most-preferred if no
    absolute majority); ties go to the Chair's own preference."""
    prefs = {n: cmo.proposal_key(m["pred"].get("policy_preference") or {}) for n, m in first.items()}
    counts = {k: sum(1 for v in prefs.values() if v == k) for k in cmo.PROPOSALS}
    top = max(counts.values())
    tied = [k for k, c in counts.items() if c == top]
    chair_pref = prefs.get(chair_name)
    if len(tied) == 1:
        key, how = tied[0], ("absolute majority" if top > len(first) / 2 else "most preferred (no absolute majority)")
    elif chair_pref in tied:
        key, how = chair_pref, "tie broken by the Chair's preference"
    else:
        order = list(cmo.PROPOSALS)
        cp = order.index(chair_pref) if chair_pref in order else order.index("hold")
        key, how = min(tied, key=lambda k: abs(order.index(k) - cp)), "tie broken toward the Chair's preference"
    return {"rule": "D33", "proposal_key": key, "how": how, "preference_counts": counts,
            "preferences": prefs, "chair_preference": chair_pref}


def rule_d32(first: Dict[str, dict]) -> dict:
    """D32 (comparison): broadest support, i.e. fewest expected dissents, then most yes votes."""
    t = tally(first)
    key = min(cmo.PROPOSALS, key=lambda k: (t[k]["expected_dissents"], -t[k]["yes"]))
    return {"rule": "D32", "proposal_key": key, "tally": t}


def decide(snapshot: str, runs_file: Path) -> dict:
    roster = json.loads((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records" / "roster.json").read_text())
    first = load_round(runs_file)
    rng = current_range(snapshot)
    d33, d32 = rule_d33(first, roster["chair"]), rule_d32(first)
    out = {}
    for r in (d33, d32):
        out[r["rule"]] = {**r, "proposal": apply(r["proposal_key"], rng), **expected(first, r["proposal_key"])}
    official = out["D33"]
    proposal = {"chair": roster["chair"], "snapshot": snapshot, "rule": "D33",
                "proposal": official["proposal"], "proposal_key": official["proposal_key"],
                "expected_vote": official["expected_vote"], "expected_dissenters": official["expected_dissenters"],
                "close_call": official["how"].startswith("tie"), "chair_view_used": official["how"].startswith("tie"),
                "support_basis": f"{official['how']}; preferred-policy counts {official['preference_counts']}",
                "comparison_D32": {"proposal_key": out["D32"]["proposal_key"], "expected_vote": out["D32"]["expected_vote"]},
                "statement_guidance": None, "citations": [], "label": cmo.LABEL}
    return {"proposal": proposal, "comparison": out}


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
    elif cmd == "decide" and len(sys.argv) == 5:
        res = decide(sys.argv[2], Path(sys.argv[3]))
        out = Path(sys.argv[4])
        out.mkdir(parents=True, exist_ok=True)
        (out / "proposal.json").write_text(json.dumps(res["proposal"], indent=1))
        (out / "comparison.json").write_text(json.dumps(res["comparison"], indent=1))
        c = res["comparison"]
        print(f"D33 (official): {c['D33']['proposal_key']} ({c['D33']['how']}), expected {c['D33']['expected_vote']}; "
              f"D32 (comparison): {c['D32']['proposal_key']}, expected {c['D32']['expected_vote']}")
    elif cmd == "check" and len(sys.argv) == 5:
        probs = check(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]))
        print("PASS" if not probs else "\n".join(f"FAIL: {x}" for x in probs))
        sys.exit(1 if probs else 0)
    elif cmd == "score" and len(sys.argv) == 4:
        print(json.dumps(score(sys.argv[2], Path(sys.argv[3])), indent=1))
    else:
        print(__doc__)
        sys.exit(2)
