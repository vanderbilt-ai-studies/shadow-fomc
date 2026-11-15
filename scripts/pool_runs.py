#!/usr/bin/env python3
"""D35: pooled official prediction across repeat runs of one snapshot (no model call).

Usage:
    python3 scripts/pool_runs.py <snapshot> <runs.json> [<runs.json> ...] [--md <out.md>] [--json <out.json>]

Each runs.json maps a voter's surname to the folder holding that run's first-round prediction.json
(the file `runner.py chair` writes as RUN/chair/runs.json; the stored backtest round is
results/chair/<snapshot>/run-1/runs.json).

D35: the official decision is the majority of all runs' first-round preferred policies pooled (as in
D33, the most-preferred option when none has an absolute majority); exact ties go to the Chair's
preference (the Chair's most frequent preference across runs). D36: if the Chair's own runs also split
evenly between the tied options, the decision is the tied option with the higher market-implied probability
in data/market-pricing.csv as of the snapshot's data cutoff; with no pricing row (or no difference between
the tied options), it is no change (hold). Predicted dissenters are
members whose mean dissent likelihood on the official decision across runs is above 50%. The pooled
split is always reported. When the actual outcome is in a later snapshot, the result is scored.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chair as chair_mod  # noqa: E402
import market_pricing as mp  # noqa: E402
import check_member_output as cmo  # noqa: E402
import score_member_runs as smr  # noqa: E402
import snapshot as snap  # noqa: E402


def pool(snapshot: str, rounds: List[Dict[str, dict]], chair_name: str, market: Optional[dict] = None) -> dict:
    """rounds: one chair.load_round() result per run. market: mp.for_snapshot() result (D36), or None."""
    voters = sorted(set().union(*[r.keys() for r in rounds]))
    prefs = {n: [cmo.proposal_key(r[n]["pred"].get("policy_preference") or {}) for r in rounds if n in r] for n in voters}
    counts = {k: sum(p.count(k) for p in prefs.values()) for k in cmo.PROPOSALS}
    total = sum(counts.values())
    top = max(counts.values())
    tied = [k for k, c in counts.items() if c == top]
    chair_counts = {k: prefs.get(chair_name, []).count(k) for k in tied}
    d36 = None
    if len(tied) == 1:
        key, how = tied[0], ("pooled absolute majority" if top > total / 2 else "pooled plurality (no absolute majority)")
    else:
        best = max(chair_counts.values())
        chair_top = [k for k, c in chair_counts.items() if c == best]
        if best > 0 and len(chair_top) == 1:
            key, how = chair_top[0], "exact pooled tie broken by the Chair's preference"
        else:
            key, how, d36 = d36_break(tied, market)
    per_run = []
    for r in rounds:
        d33 = chair_mod.rule_d33(r, chair_name)
        per_run.append({"D33": d33["proposal_key"], "how": d33["how"], "counts": d33["preference_counts"]})
    out = {"snapshot": snapshot, "rule": "D35", "runs": len(rounds), "preferences_pooled": total,
           "pooled_counts": counts, "pooled_split": " vs ".join(f"{c} {k}" for k, c in counts.items() if c),
           "decision": key, "how": how, "D36": d36, "chair": chair_name,
           "chair_preferences": prefs.get(chair_name, []), "per_run_D33": per_run,
           "preferences_by_member": prefs, "label": cmo.LABEL}
    if key:
        mean_lik = {}
        for n in voters:
            liks = [r[n]["lik"][key] for r in rounds if n in r]
            mean_lik[n] = {"mean": round(sum(liks) / len(liks), 1), "by_run": liks,
                           "derived_runs": sum(1 for r in rounds if n in r and r[n]["derived"])}
        out["mean_dissent_likelihood"] = mean_lik
        out["predicted_dissenters"] = sorted((n for n, v in mean_lik.items() if v["mean"] > 50),
                                             key=lambda n: -mean_lik[n]["mean"])
        out["predicted_vote"] = f"{len(voters) - len(out['predicted_dissenters'])}-{len(out['predicted_dissenters'])}"
    return out


def d36_break(tied: List[str], market: Optional[dict]) -> tuple:
    """D36: exact pooled tie with the Chair split evenly -> the tied option with the higher market-implied
    probability as of the data cutoff; no pricing row (or equal probabilities) -> no change (hold)."""
    if not market:
        return "hold", "exact pooled tie, Chair split evenly; no market pricing row: no change (D36)", {"market": None}
    probs = {k: market["probabilities"].get(k, 0.0) for k in tied}
    best = max(probs.values())
    top = [k for k, v in probs.items() if v == best]
    info = {"market_as_of": market["as_of_date"], "source": market["source"], "tied_probabilities": probs}
    if len(top) == 1:
        return top[0], f"exact pooled tie, Chair split evenly; higher market-implied probability as of {market['as_of_date']} (D36)", info
    return "hold", "exact pooled tie, Chair split evenly; market pricing does not separate the tied options: no change (D36)", info


def score(result: dict) -> dict:
    meeting = snap.load_meetings()[result["snapshot"]]
    rec = smr.actual(meeting["meeting_end"])
    if rec is None:
        return {"available": False}
    act = smr.key_for(rec["change"])
    actual_d = sorted(d["name"] for d in rec["dissents"])
    pred_d = result.get("predicted_dissenters", [])
    lik = result.get("mean_dissent_likelihood", {})
    briers = [smr.brier_fn(v["mean"] / 100, n in actual_d) for n, v in lik.items()]
    return {"available": True, "actual_decision": act, "actual_vote": f"{rec['vote_for']}-{rec['vote_against']}",
            "actual_dissenters": actual_d, "decision_right": result["decision"] == act,
            "dissenters_right": sorted(set(pred_d) & set(actual_d)),
            "false_dissenters": sorted(set(pred_d) - set(actual_d)), "missed_dissenters": sorted(set(actual_d) - set(pred_d)),
            "brier_mean_likelihood": round(sum(briers) / len(briers), 3) if briers else None,
            "note": "Brier here uses each member's mean likelihood on the pooled decision",
            "market_baseline": market_baseline(meeting["meeting_end"], act)}


def market_baseline(meeting_end: str, actual_key: str) -> Optional[dict]:
    """D2 rate baseline: the market's most likely outcome (latest pricing before the decision day)."""
    m = mp.latest(meeting_end)
    if not m:
        return None
    return {"most_likely": m["most_likely"], "right": m["most_likely"] == actual_key,
            "probability_on_actual": m["probabilities"].get(actual_key, 0.0), "as_of_date": m["as_of_date"],
            "source": m["source"], "source_date": m["source_date"], "notes": m["notes"]}


def markdown(r: dict, s: dict, sources: List[str]) -> str:
    L = [f"## D35 pooled prediction — {r['snapshot']}", "",
         f"Runs pooled: {r['runs']} ({r['preferences_pooled']} first-round preferred policies). Sources: "
         + ", ".join(f"`{x}`" for x in sources) + ".", "",
         f"- **Pooled split:** {r['pooled_split']}",
         f"- **Official decision (D35):** {r['decision']} — {r['how']}",
         f"- Chair ({r['chair']}) preferences across runs: {', '.join(str(x) for x in r['chair_preferences'])}",
         "- Per-run D33: " + "; ".join(f"run {i + 1}: {p['D33']} ({p['how']})" for i, p in enumerate(r["per_run_D33"]))]
    if r.get("decision"):
        L.append(f"- **Predicted dissenters** (mean dissent likelihood > 50% on {r['decision']}): "
                 f"{', '.join(r['predicted_dissenters']) or 'none'}; predicted vote {r['predicted_vote']}")
        L += ["", f"| Member | Preferred policy by run | Dissent likelihood on {r['decision']} by run | Mean |",
              "| --- | --- | --- | --- |"]
        for n, v in sorted(r["mean_dissent_likelihood"].items(), key=lambda x: -x[1]["mean"]):
            der = f" ({v['derived_runs']} derived)" if v["derived_runs"] else ""
            L.append(f"| {n} | {', '.join(str(x) for x in r['preferences_by_member'][n])} | "
                     f"{', '.join(str(x) for x in v['by_run'])}{der} | {v['mean']} |")
    if s.get("available"):
        L += ["", f"**Score vs. actual** ({s['actual_decision']}, vote {s['actual_vote']}, dissenters: "
              f"{', '.join(s['actual_dissenters']) or 'none'}): decision {'✓' if s['decision_right'] else '✗'}; "
              f"dissenters right: {', '.join(s['dissenters_right']) or 'none'}; false: {', '.join(s['false_dissenters']) or 'none'}; "
              f"missed: {', '.join(s['missed_dissenters']) or 'none'}; Brier (mean likelihoods) {s['brier_mean_likelihood']}."]
        mb = s.get("market_baseline")
        L.append("" if not mb else
                 f"Market baseline (D2): {mb['most_likely']} {'✓' if mb['right'] else '✗'} "
                 f"({mb['probability_on_actual']}% on the actual outcome; {mb['source']}, as of {mb['as_of_date']})."
                 + (f" Note: {mb['notes']}" if mb["notes"] else ""))
        if not mb:
            L.append("Market baseline (D2): no pricing recorded.")
    L += ["", f"*{cmo.LABEL}*"]
    return "\n".join(L) + "\n"


def main(argv: List[str]) -> dict:
    args, md_out, json_out = list(argv), None, None
    for flag in ("--md", "--json"):
        if flag in args:
            i = args.index(flag)
            if flag == "--md":
                md_out = Path(args[i + 1])
            else:
                json_out = Path(args[i + 1])
            del args[i:i + 2]
    if len(args) < 2:
        print(__doc__)
        raise SystemExit(2)
    snapshot, files = args[0], args[1:]
    roster = json.loads((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records" / "roster.json").read_text())
    rounds = [chair_mod.load_round(Path(f)) for f in files]
    res = pool(snapshot, rounds, roster["chair"], mp.for_snapshot(snapshot))
    sc = score(res)
    res["score"] = sc
    md = markdown(res, sc, files)
    if md_out:
        md_out.write_text(md)
    if json_out:
        json_out.write_text(json.dumps(res, indent=1))
    print(md)
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
