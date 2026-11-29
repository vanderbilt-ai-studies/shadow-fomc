#!/usr/bin/env python3
"""Headline report (D5, #12): a meeting's early and final runs side by side, kept apart from the backtests.

Usage:
    python3 scripts/december_report.py <decision-day> [--results <dir>] [--md <out.md>]

For every registered snapshot of that decision day (e.g. <day>-early and <day>-final), reports the D35 pooled
prediction and its split, each run's D33 call and vote (with the spread across runs), dissents by type (D16),
statement and dots scores, and the baselines (market pricing D2, no change, D31). Before the decision every
score cell says "pending"; once a later snapshot has the actual outcome, rerun to fill them. Rehearsal runs are
never included. The early run is scored against the same day-before market baseline, which saw more data
than the early run did (SPEC §4).
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_artifact_data as bad  # noqa: E402
import check_member_output as cmo  # noqa: E402
import market_pricing as mp  # noqa: E402
import scorer_lock  # noqa: E402
import snapshot as snap  # noqa: E402

PENDING = "pending"


def fmt(x) -> str:
    return "—" if x is None else str(x)


def tick(b: Optional[bool]) -> str:
    return PENDING if b is None else ("✓" if b else "✗")


def variant_column(rec: Optional[dict]) -> dict:
    """One column of the report: every cell as text."""
    if rec is None:
        return {"status": "no runs yet"}
    runs = rec["runs"]
    scores = [rec["scores"].get(r["run"]) for r in runs]
    scored = [s for s in scores if s and not s.get("error")]
    P = rec.get("pooled") or {}
    ps = P.get("score") or {}
    col = {"status": f"{len(runs)} run(s)" + (" — TEST DATA" if rec.get("mock") else ""),
           "snapshot": f"{rec['snapshot']} ({'frozen' if rec['frozen'] else 'NOT frozen'})",
           "pooled": f"{P.get('decision')} — {P.get('how')}" if P else "—",
           "split": P.get("pooled_split", "—"),
           "pooled_dissenters": ", ".join(P.get("predicted_dissenters", [])) or "none",
           "per_run": "; ".join(f"{r['run']}: {r['chair']['D33']} {r['vote']['for']}–{r['vote']['against']}" for r in runs),
           "spread_dissents": (f"{min(r['vote']['against'] for r in runs)}–{max(r['vote']['against'] for r in runs)} per run"),
           "decision_score": tick(ps.get("decision_right")) if ps.get("available") else PENDING,
           "pooled_dissent_score": (f"right {', '.join(ps['dissenters_right']) or 'none'}; false {', '.join(ps['false_dissenters']) or 'none'}; "
                                    f"missed {', '.join(ps['missed_dissenters']) or 'none'}") if ps.get("available") else PENDING}
    if scored:
        rate = [s["dissent_types"]["model"]["rate"]["voter_and_lean"] for s in scored]
        guid = [s["dissent_types"]["model"]["guidance"]["voter_and_lean"] for s in scored]
        pr = lambda xs: "; ".join(f"{fmt(x['precision'])}/{fmt(x['recall'])}" for x in xs)  # noqa: E731
        briers = [s["votes"]["model_brier"] for s in scored if s["votes"]["model_brier"] is not None]
        sims = [s["statement"].get("word_similarity") for s in scored if "word_similarity" in s.get("statement", {})]
        col.update({
            "rate_dissents": pr(rate), "guidance_dissents": pr(guid),
            "votes_on_actual": "; ".join(s["votes"]["members_right_on_actual_proposal"] for s in scored),
            "brier": f"{min(briers)}–{max(briers)}" if briers else "—",
            "statement": f"{min(sims)}–{max(sims)} (copy last {scored[0]['statement'].get('copy_last_baseline_similarity')})" if sims else "—",
            "dots": "; ".join(str(s["dots"]["abs_error"]) for s in scored if s.get("dots")) or "—",
            "baseline_votes": f"majority {scored[0]['votes']['baseline1_right']}; repeat {scored[0]['votes']['baseline2_right']}",
            "baseline_brier": f"majority {scored[0]['votes']['baseline1_brier']}; repeat {scored[0]['votes']['baseline2_brier']}",
        })
    else:
        for k in ("rate_dissents", "guidance_dissents", "votes_on_actual", "brier", "statement", "dots", "baseline_votes", "baseline_brier"):
            col[k] = PENDING
    return col


ROWS = [("status", "Runs"), ("snapshot", "Snapshot"), ("pooled", "**Official prediction (D35)**"), ("split", "Pooled split"),
        ("pooled_dissenters", "Predicted dissenters (mean likelihood > 50%)"), ("per_run", "Each run (D33, vote)"),
        ("spread_dissents", "Spread: dissents per run"), ("decision_score", "Decision vs. actual"),
        ("pooled_dissent_score", "Pooled dissenters vs. actual"), ("rate_dissents", "Rate dissents, voter + lean (P/R per run)"),
        ("guidance_dissents", "Guidance dissents, voter + lean (P/R per run)"), ("votes_on_actual", "Member votes on the actual proposal (per run)"),
        ("brier", "Dissent Brier (range across runs)"), ("baseline_votes", "D31 baselines, votes"), ("baseline_brier", "D31 baselines, Brier"),
        ("statement", "Statement word similarity (range)"), ("dots", "Dots median abs. error (per run; partial: voters vs. participants who submitted, D38)")]


def report(day: str, results_dir: Path) -> str:
    meetings = snap.load_meetings()
    variants = sorted(n for n, m in meetings.items() if m["meeting_end"] == day)
    if not variants:
        raise SystemExit(f"no registered snapshot has decision day {day}")
    cols = {}
    for n in variants:
        d = results_dir / n
        rec = bad.meeting_record(n, d, results_dir) if d.is_dir() else None
        if rec and rec["role"] != "headline":
            rec = None  # backtests and rehearsals never appear in the headline report
        cols[n] = variant_column(rec)
    market = mp.latest(day)
    act = bad.sc.smr.actual(day)
    L = [f"# Headline report — {day} meeting", "",
         "**Simulation — not statements by Federal Reserve officials.** Early and final runs side by side (D5); backtests are reported separately.", "",
         "| | " + " | ".join(f"`{n}`" for n in variants) + " |", "| --- |" + " --- |" * len(variants)]
    for key, label in ROWS:
        L.append(f"| {label} | " + " | ".join(cols[n].get(key, "—") for n in variants) + " |")
    L += ["", "## Decision baselines"]
    L.append(f"- Actual: {bad.sc.smr.key_for(act['change'])} to {act['target_range']}, vote {act['vote_for']}–{act['vote_against']}, "
             f"dissenters {', '.join(d['name'] for d in act['dissents']) or 'none'}" if act else "- Actual: **pending** (rerun after the decision is in a snapshot).")
    L.append(f"- Market pricing (D2): {market['probabilities']} as of {market['as_of_date']} ({market['source']}); most likely {market['most_likely']}"
             + (f" {tick(market['most_likely'] == bad.sc.smr.key_for(act['change']))}" if act else "")
             + ". The early run is scored against this same day-before baseline, which saw more data than the early run did."
             if market else "- Market pricing (D2): **not recorded yet** (`data/market-pricing.csv`).")
    L.append("- No change: hold" + (f" {tick(bad.sc.smr.key_for(act['change']) == 'hold')}" if act else ""))
    L += ["", "## Scorer integrity (#18)", "", scorer_lock.status_line(), "", f"*{cmo.LABEL}*"]
    return "\n".join(L) + "\n"


def main(argv: List[str]) -> str:
    if not argv:
        print(__doc__)
        raise SystemExit(2)
    results_dir = Path(argv[argv.index("--results") + 1]).resolve() if "--results" in argv else snap.REPO_ROOT / "results"
    md = report(argv[0], results_dir)
    if "--md" in argv:
        Path(argv[argv.index("--md") + 1]).write_text(md)
    print(md)
    return md


if __name__ == "__main__":
    main(sys.argv[1:])
