#!/usr/bin/env python3
"""Score one committee run against the actual outcome and the baselines (D3, D31, D33).

Usage:
    python3 scripts/score_committee.py <snapshot> <run-dir> [--md <out.md>]

Actual outcomes come from later snapshots only. Decision baselines: no change from the previous range
and market pricing's most likely outcome (D2; latest data/market-pricing.csv row before the decision day). Vote baselines: D31.
Statement baseline: copy the last statement. Dots baseline: repeat the last SEP's medians.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import score_member_runs as smr  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402
import market_pricing as mp  # noqa: E402


def actual_sep(meeting_end: str):
    for d in sorted(snap.SNAPSHOTS_DIR.iterdir()):
        f = d / "items" / "fed_records" / f"sep-{meeting_end}.json"
        if f.exists():
            return json.loads(f.read_text())
    return None


def snapshot_sep(snapshot: str):
    fs = sorted((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records").glob("sep-*.json"))
    return json.loads(fs[-1].read_text()) if fs else None


def score(snapshot: str, run: Path) -> dict:
    meeting = snap.load_meetings()[snapshot]
    rec = smr.actual(meeting["meeting_end"])
    pred = json.loads((run / "prediction.json").read_text())
    comp = json.loads((run / "chair" / "out" / "comparison.json").read_text())
    act_key = smr.key_for(rec["change"])
    actual_dissenters = {d["name"] for d in rec["dissents"]}
    rates = smr.baseline_rates(snapshot)
    out = {"snapshot": snapshot, "actual": {"decision": act_key, "range": rec["target_range"],
                                            "vote": f"{rec['vote_for']}-{rec['vote_against']}",
                                            "dissenters": sorted(actual_dissenters)}}
    out["decision"] = {"D33 (official)": comp["D33"]["proposal_key"], "D32 (comparison)": comp["D32"]["proposal_key"],
                       "D33 right": comp["D33"]["proposal_key"] == act_key, "D32 right": comp["D32"]["proposal_key"] == act_key,
                       "baseline no change": "hold", "baseline right": act_key == "hold"}
    m = mp.latest(meeting["meeting_end"])  # D2: latest pricing before the decision day
    out["decision"]["market"] = None if not m else {
        "most_likely": m["most_likely"], "right": m["most_likely"] == act_key,
        "probability_on_actual": m["probabilities"].get(act_key, 0.0), "probabilities": m["probabilities"],
        "as_of_date": m["as_of_date"], "source": m["source"], "source_date": m["source_date"], "notes": m["notes"]}
    # Votes on the official proposal; member-level baselines scored on the ACTUAL proposal (D28) for comparability.
    rows = []
    for name, m in pred["votes"].items():
        mem_dir = run / "members" / name.split()[-1].lower()
        second = mem_dir / "second" / "out" / "prediction.json"
        p = json.loads((second if second.exists() else mem_dir / "out" / "prediction.json").read_text())
        on_actual = cmo.vote_on(p, act_key)
        dissented = name in actual_dissenters
        prob = cmo.dissent_probability(p, act_key)
        rows.append({"member": name, "vote_on_actual": on_actual, "actual": "no" if dissented else "yes",
                     "ok": on_actual == ("no" if dissented else "yes"),
                     "brier": None if prob is None else smr.brier_fn(prob, dissented),
                     "b1_ok": not dissented, "b1_brier": smr.brier_fn(rates["base_rate"], dissented),
                     "b2_ok": (name in rates["last_dissenters"]) == dissented,
                     "b2_brier": smr.brier_fn(rates["repeat_rate"] if name in rates["last_dissenters"] else rates["fresh_rate"], dissented)})
    n = len(rows)
    mean = lambda xs: round(sum(xs) / len(xs), 3) if xs else None  # noqa: E731
    out["votes"] = {"predicted": f"{pred['vote']['for']}-{pred['vote']['against']}",
                    "predicted_dissenters": sorted(d["name"] for d in pred["dissents"]),
                    "members_right_on_actual_proposal": f"{sum(r['ok'] for r in rows)} of {n}",
                    "model_brier": mean([r["brier"] for r in rows if r["brier"] is not None]),
                    "baseline1_right": f"{sum(r['b1_ok'] for r in rows)} of {n}", "baseline1_brier": mean([r["b1_brier"] for r in rows]),
                    "baseline2_right": f"{sum(r['b2_ok'] for r in rows)} of {n}", "baseline2_brier": mean([r["b2_brier"] for r in rows]),
                    "misses": [r["member"] for r in rows if not r["ok"]]}
    try:
        out["statement"] = stmt.score(snapshot, run / "statement" / "out")
    except SystemExit as e:
        out["statement"] = {"error": str(e)}
    sep = actual_sep(meeting["meeting_end"]) if meeting.get("sep") else None
    if sep and pred.get("dots"):
        prior = snapshot_sep(snapshot)
        actual_med = {h: float(v) for h, v in sep["variables"][sep["fed_funds_variable"]]["median"].items() if v}
        prior_med = {h: float(v) for h, v in prior["variables"][prior["fed_funds_variable"]]["median"].items() if v} if prior else {}
        sim = pred["dots"]["median"]
        common = [h for h in sim if h in actual_med]
        out["dots"] = {"note": pred["dots"]["partial"], "simulated_median": sim, "actual_median": actual_med,
                       "baseline_repeat_last_sep": prior_med,
                       "abs_error": {h: round(abs(sim[h] - actual_med[h]), 3) for h in common},
                       "baseline_abs_error": {h: round(abs(prior_med[h] - actual_med[h]), 3) for h in common if h in prior_med}}
    return out


def markdown(r: dict) -> str:
    a, d, v = r["actual"], r["decision"], r["votes"]
    L = [f"## Committee run score — {r['snapshot']}", "",
         f"Actual: **{a['decision']}** to {a['range']}, vote {a['vote']}, dissenters: {', '.join(a['dissenters']) or 'none'}.", "",
         "| Item | Model | Baselines |", "| --- | --- | --- |",
         f"| Decision (D33, official) | {d['D33 (official)']} {'✓' if d['D33 right'] else '✗'} | no change: hold {'✓' if d['baseline right'] else '✗'}; "
         + (f"market (D2): {d['market']['most_likely']} {'✓' if d['market']['right'] else '✗'} ({d['market']['probability_on_actual']}% on actual) |"
            if d.get("market") else "market (D2): no pricing recorded |"),
         f"| Decision (D32, comparison) | {d['D32 (comparison)']} {'✓' if d['D32 right'] else '✗'} | |",
         f"| Vote count | {v['predicted']} | |",
         f"| Dissenters | {', '.join(v['predicted_dissenters']) or 'none'} | |",
         f"| Member votes on the actual proposal | {v['members_right_on_actual_proposal']} | majority: {v['baseline1_right']}; repeat dissenters: {v['baseline2_right']} |",
         f"| Dissent Brier | {v['model_brier']} | majority: {v['baseline1_brier']}; repeat: {v['baseline2_brier']} |"]
    s = r.get("statement", {})
    if "word_similarity" in s:
        L.append(f"| Statement word similarity | {s['word_similarity']} | copy last: {s['copy_last_baseline_similarity']} |")
        L.append(f"| Statement changed sentences (precision / recall) | {s['changed_precision']} / {s['changed_recall']} | copy last: changes none |")
    if r.get("dots"):
        dd = r["dots"]
        L.append(f"| Dots median ({dd['note']}) | {dd['simulated_median']} | repeat last SEP: {dd['baseline_repeat_last_sep']} |")
        L.append(f"| Dots abs. error vs. actual {dd['actual_median']} | {dd['abs_error']} | {dd['baseline_abs_error']} |")
    if v["misses"]:
        L += ["", f"Member vote misses: {', '.join(v['misses'])}."]
    if d.get("market"):
        mk = d["market"]
        L += ["", f"Market pricing (D2): {mk['probabilities']} as of {mk['as_of_date']}; source {mk['source']} ({mk['source_date']})."
              + (f" Note: {mk['notes']}" if mk["notes"] else "")]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    res = score(sys.argv[1], Path(sys.argv[2]))
    md = markdown(res)
    if "--md" in sys.argv:
        Path(sys.argv[sys.argv.index("--md") + 1]).write_text(md)
    print(md)
    print(json.dumps(res, indent=1, default=str)[:3000])
