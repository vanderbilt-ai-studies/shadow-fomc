#!/usr/bin/env python3
"""Score standalone member runs against what actually happened (D28).

The actual proposal and each member's actual vote come from the vote record in a LATER snapshot
(the meeting's own record is never in the snapshot the run used). The member's vote is read from
its voting rule for the actual proposal (D29); its standalone guess of the proposal is reported
but not scored.

Usage:
    python3 scripts/score_member_runs.py <run-name> <surname> [<surname> ...]
Looks for results/pilot/<snapshot>/<surname>/<run-name>/ for each backtest snapshot.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import snapshot as snap  # noqa: E402

RESULTS = snap.REPO_ROOT / "results" / "pilot"


def actual(meeting_end: str):
    """The vote record for a meeting, from the first later snapshot that contains it."""
    for d in sorted(snap.SNAPSHOTS_DIR.iterdir()):
        f = d / "items" / "fed_records" / f"vote-record-{meeting_end}.json"
        if f.exists():
            return json.loads(f.read_text())
    return None


def key_for(change) -> str:
    bp = round((change or 0) * 100)
    return "hold" if bp == 0 else f"{'raise' if bp > 0 else 'lower'}_{abs(bp)}"


def score(run: str, surnames):
    meetings = snap.load_meetings()
    rows = []
    for snap_dir in sorted(RESULTS.iterdir()):
        name = snap_dir.name
        rec = actual(meetings[name]["meeting_end"]) if name in meetings else None
        if rec is None:
            continue
        act_key = key_for(rec["change"])
        for s in surnames:
            d = snap_dir / s / run
            if not (d / "prediction.json").exists():
                continue
            p = json.loads((d / "prediction.json").read_text())
            dis = {x["name"]: x for x in rec["dissents"]}
            member = p.get("member", s)
            actual_vote = "no" if member in dis else "yes"
            actual_pref = key_for(dis[member]["preferred_change"]) if member in dis else act_key
            derived = cmo.vote_on(p, act_key)
            pref = cmo.proposal_key(p.get("policy_preference") or {})
            guess = cmo.proposal_key(p.get("expected_proposal") or {})
            chk = cmo.check(snap.SNAPSHOTS_DIR / name, d)
            prob = cmo.dissent_probability(p, act_key)
            brier = None if prob is None else round((prob - (1.0 if actual_vote == "no" else 0.0)) ** 2, 4)
            rows.append({"snapshot": name, "member": member, "actual_proposal": act_key,
                         "vote_on_actual": derived, "actual_vote": actual_vote, "vote_ok": derived == actual_vote,
                         "preferred": pref, "actual_preferred": actual_pref, "pref_ok": pref == actual_pref,
                         "guessed_proposal": guess, "guess_ok": guess == act_key,
                         "unclear": derived == "unclear", "dissent_prob": prob, "brier": brier, "checker_ok": chk["ok"], "problems": chk["problems"],
                         "citations": len(chk["citations"])})
    return rows


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    rows = score(sys.argv[1], sys.argv[2:])
    for r in rows:
        print(f"{r['snapshot']} {r['member']:22} actual proposal {r['actual_proposal']:8} | vote by rule "
              f"{r['vote_on_actual']:7} vs {r['actual_vote']:3} {'OK' if r['vote_ok'] else 'WRONG'} | preferred "
              f"{r['preferred']} vs {r['actual_preferred']} {'OK' if r['pref_ok'] else 'WRONG'} | own guess "
              f"{r['guessed_proposal']} ({'right' if r['guess_ok'] else 'wrong'}) | {r['citations']} cites, checker "
              f"{'pass' if r['checker_ok'] else r['problems']}"
              + ("" if r["brier"] is None else f" | P(dissent) {r['dissent_prob']:.2f}, Brier {r['brier']:.3f}"))
    ok = sum(r["vote_ok"] for r in rows)
    print(f"votes on the actual proposal: {ok} of {len(rows)} match")
    briers = [r["brier"] for r in rows if r["brier"] is not None]
    if briers:
        print(f"dissent Brier score (D30): mean {sum(briers) / len(briers):.3f} over {len(briers)} runs "
              "(0 = perfect; 0.25 = always saying 50%)")
    sys.exit(0 if rows and ok == len(rows) else 1)
