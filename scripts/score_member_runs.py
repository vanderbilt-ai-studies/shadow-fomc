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


def baseline_rates(snapshot_name: str) -> dict:
    """D31: historical dissent rates from the snapshot's own vote records (known before the meeting).

    base_rate: dissents per voter-vote. repeat_rate: share of a meeting's dissenters who dissented again
    at the next meeting. fresh_rate: dissents per voter-vote among members who had not dissented at
    the previous meeting. last_dissenters: who dissented at the most recent meeting in the snapshot.
    """
    recs = sorted((json.loads(f.read_text()) for f in (snap.SNAPSHOTS_DIR / snapshot_name / "items" / "fed_records")
                   .glob("vote-record-*.json")), key=lambda r: r["meeting"])
    voters = sum(r["vote_for"] + r["vote_against"] for r in recs)
    dissents = sum(len(r["dissents"]) for r in recs)
    prior = repeats = fresh = fresh_pool = 0
    for a, b in zip(recs, recs[1:]):
        before = {d["name"] for d in a["dissents"]}
        after = {d["name"] for d in b["dissents"]}
        prior += len(before)
        repeats += len(before & after)
        fresh += len(after - before)
        fresh_pool += b["vote_for"] + b["vote_against"] - len(before)
    return {"base_rate": dissents / voters if voters else 0.0,
            "repeat_rate": repeats / prior if prior else 0.0,
            "fresh_rate": fresh / fresh_pool if fresh_pool else 0.0,
            "last_dissenters": {d["name"] for d in recs[-1]["dissents"]} if recs else set()}


def brier_fn(p: float, dissented: bool) -> float:
    return round((p - (1.0 if dissented else 0.0)) ** 2, 4)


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
            rates = baseline_rates(name)
            dissented = actual_vote == "no"
            b1_vote, b1_p = "yes", rates["base_rate"]
            repeat = member in rates["last_dissenters"]
            b2_vote, b2_p = ("no", rates["repeat_rate"]) if repeat else ("yes", rates["fresh_rate"])
            prob = cmo.dissent_probability(p, act_key)
            brier = None if prob is None else brier_fn(prob, dissented)
            rows.append({"snapshot": name, "member": member, "actual_proposal": act_key,
                         "vote_on_actual": derived, "actual_vote": actual_vote, "vote_ok": derived == actual_vote,
                         "preferred": pref, "actual_preferred": actual_pref, "pref_ok": pref == actual_pref,
                         "guessed_proposal": guess, "guess_ok": guess == act_key,
                         "unclear": derived == "unclear", "dissent_prob": prob, "brier": brier,
                         "b1_vote_ok": b1_vote == actual_vote, "b1_brier": brier_fn(b1_p, dissented),
                         "b2_vote": b2_vote, "b2_vote_ok": b2_vote == actual_vote, "b2_brier": brier_fn(b2_p, dissented), "checker_ok": chk["ok"], "problems": chk["problems"],
                         "citations": len(chk["citations"])})
    return rows


def summary(rows) -> str:
    """D31: model vs. baselines on vote accuracy and Brier score (same rows for all three)."""
    n = len(rows)
    with_p = [r for r in rows if r["brier"] is not None]
    mean = lambda xs: sum(xs) / len(xs) if xs else float("nan")  # noqa: E731
    lines = ["| Predictor | Votes right | Mean dissent Brier |", "| --- | --- | --- |",
             f"| Model (voting rule / dissent likelihood) | {sum(r['vote_ok'] for r in rows)} of {n} | "
             + (f"{mean([r['brier'] for r in with_p]):.3f} ({len(with_p)} runs)" if with_p else "n/a (no likelihoods)") + " |",
             f"| Baseline 1: everyone votes with the majority | {sum(r['b1_vote_ok'] for r in rows)} of {n} | "
             f"{mean([r['b1_brier'] for r in rows]):.3f} |",
             f"| Baseline 2: last meeting's dissenters dissent again | {sum(r['b2_vote_ok'] for r in rows)} of {n} | "
             f"{mean([r['b2_brier'] for r in rows]):.3f} |"]
    if with_p and len(with_p) < n:
        lines.append(f"| Baselines on the same {len(with_p)} runs | {sum(r['b1_vote_ok'] for r in with_p)} / "
                     f"{sum(r['b2_vote_ok'] for r in with_p)} of {len(with_p)} | {mean([r['b1_brier'] for r in with_p]):.3f} / "
                     f"{mean([r['b2_brier'] for r in with_p]):.3f} |")
    return "\n".join(lines)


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
    print(summary(rows))
    sys.exit(0 if rows and ok == len(rows) else 1)
