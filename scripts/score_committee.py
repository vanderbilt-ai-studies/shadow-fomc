#!/usr/bin/env python3
"""Score one committee run against the actual outcome and the baselines (D3, D31, D33).

Usage:
    python3 scripts/score_committee.py <snapshot> <run-dir> [--md <out.md>]
    python3 scripts/score_committee.py self-check <snapshot>     # the actual outcome scored as a prediction must be perfect

Rehearsal runs are refused (D15, #13). Dissents are scored separately for rate and guidance dissents (D16): for each type,
which voters dissented and with which lean (precision and recall); a dissent whose type or lean is unclassified is
excluded and listed for the owner.

Actual outcomes come from later snapshots only. Decision baselines: no change from the previous range
and market pricing's most likely outcome (D2; latest data/market-pricing.csv row before the decision day). Vote baselines: D31.
Statement baseline: copy the last statement. Dots baseline: repeat the last SEP's medians.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import score_member_runs as smr  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402
import market_pricing as mp  # noqa: E402
from checks import fed_records as fr_checks  # noqa: E402


def actual_sep(meeting_end: str):
    for d in sorted(snap.SNAPSHOTS_DIR.iterdir()):
        f = d / "items" / "fed_records" / f"sep-{meeting_end}.json"
        if f.exists():
            return json.loads(f.read_text())
    return None


def snapshot_sep(snapshot: str):
    fs = sorted((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records").glob("sep-*.json"))
    return json.loads(fs[-1].read_text()) if fs else None


def sep_participants(sep: dict):
    """D38: how many participants submitted projections for this SEP, read from the SEP's own sentence
    ("Eighteen participants submitted ..."), falling back to the largest per-horizon dot count."""
    note = sep.get("participants_note")
    per = fr_checks.expected_participants(note, list(sep.get("dots") or {})) if note else None
    if per:
        return max(per.values())
    counts = (sep.get("participants_per_horizon") or {}).values()
    return max(counts) if counts else None


def dots_label(n_voters: int, sep) -> str:
    """D38 display label for the partial dot comparison (no numbers change)."""
    n = sep_participants(sep) if sep else None
    return (f"{n_voters} voters of {n} participants who submitted projections" if n else
            f"{n_voters} voters; participant count known once the SEP is released")


TYPES = ("rate", "guidance")
LEANS = ("hawkish", "dovish")


def classified(d: dict) -> bool:
    return d.get("type") in TYPES and d.get("lean") in LEANS


def pr(pred: set, act: set) -> dict:
    tp = pred & act
    return {"predicted": sorted(pred), "actual": sorted(act), "right": sorted(tp),
            "precision": round(len(tp) / len(pred), 3) if pred else None,
            "recall": round(len(tp) / len(act), 3) if act else None}


def dissent_types(pred_dissents: list, actual_dissents: list) -> dict:
    """D16: per type, precision/recall on (voter, lean) and on voter alone; unclassified dissents excluded and listed."""
    out = {"excluded": [{"side": side, "name": d.get("name"), "type": d.get("type"), "lean": d.get("lean")}
                        for side, ds in (("predicted", pred_dissents), ("actual", actual_dissents)) for d in ds if not classified(d)]}
    for t in TYPES:
        P = {(d["name"], d["lean"]) for d in pred_dissents if classified(d) and d["type"] == t}
        A = {(d["name"], d["lean"]) for d in actual_dissents if classified(d) and d["type"] == t}
        out[t] = {"voter_and_lean": pr({f"{n} ({l})" for n, l in P}, {f"{n} ({l})" for n, l in A}),
                  "voter_only": pr({n for n, _ in P}, {n for n, _ in A})}
    return out


def last_meeting_dissents(snapshot: str) -> list:
    """D31/§6 baseline: the previous meeting's dissenters, by type (from the snapshot's own vote records)."""
    recs = sorted((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records").glob("vote-record-*.json"))
    return json.loads(recs[-1].read_text())["dissents"] if recs else []


def refuse_rehearsal(run: Path):
    meta = run / "run.json"
    if meta.exists() and json.loads(meta.read_text()).get("kind") == "rehearsal":
        raise SystemExit(f"{run} is a rehearsal run; rehearsals are never scored (D15, #13)")


def score(snapshot: str, run: Path) -> dict:
    refuse_rehearsal(run)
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
    out["dissent_types"] = {"model": dissent_types(pred.get("dissents", []), rec["dissents"]),
                            "baseline_no_dissents": dissent_types([], rec["dissents"]),
                            "baseline_last_meeting": dissent_types(last_meeting_dissents(snapshot), rec["dissents"])}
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
        out["dots"] = {"note": dots_label(len(pred["votes"]), sep), "simulated_median": sim, "actual_median": actual_med,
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
    fmt = lambda x: "—" if x is None else x  # noqa: E731
    dt = r.get("dissent_types")
    if dt:
        for t in TYPES:
            m, b0, b1 = (dt[k][t]["voter_and_lean"] for k in ("model", "baseline_no_dissents", "baseline_last_meeting"))
            L.append(f"| {t.capitalize()} dissents, voter + lean (precision / recall) | {fmt(m['precision'])} / {fmt(m['recall'])} "
                     f"(predicted: {', '.join(m['predicted']) or 'none'}) | no dissents: {fmt(b0['precision'])} / {fmt(b0['recall'])}; "
                     f"last meeting's: {fmt(b1['precision'])} / {fmt(b1['recall'])} |")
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
    if dt and dt["model"]["excluded"]:
        L += ["", "Excluded from dissent scoring (type or lean unclassified; NEEDS YOU): "
              + "; ".join(f"{e['side']} {e['name']} ({e['type']}, {e['lean']})" for e in dt["model"]["excluded"]) + "."]
    if dt:
        L += ["", "Dissent precision is — when none were predicted; recall is — when none occurred."]
    if d.get("market"):
        mk = d["market"]
        L += ["", f"Market pricing (D2): {mk['probabilities']} as of {mk['as_of_date']}; source {mk['source']} ({mk['source_date']})."
              + (f" Note: {mk['notes']}" if mk["notes"] else "")]
    return "\n".join(L) + "\n"


def actual_as_prediction(snapshot: str, run: Path) -> Path:
    """Build a run folder whose 'prediction' is the actual outcome (for the perfect-score self-check, #12)."""
    meeting = snap.load_meetings()[snapshot]
    rec = smr.actual(meeting["meeting_end"])
    if rec is None:
        raise SystemExit(f"actual outcome for {meeting['meeting_end']} not in any snapshot yet")
    key = smr.key_for(rec["change"])
    voters = json.loads((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records" / "roster.json").read_text())["voters"]
    dissenters = {d["name"] for d in rec["dissents"]}
    votes = {}
    for v in voters:
        no = v in dissenters
        rule = {k: ("yes" if (k == key) != no else "no") for k in cmo.PROPOSALS}
        lik = {k: (0 if rule[k] == "yes" else 100) for k in cmo.PROPOSALS}
        mdir = run / "members" / v.split()[-1].lower() / "out"
        mdir.mkdir(parents=True, exist_ok=True)
        (mdir / "prediction.json").write_text(json.dumps({"member": v, "voting_rule": rule, "dissent_likelihood": lik}))
        votes[v] = {"vote": "no" if no else "yes"}
    pred = {"snapshot": snapshot, "decision": {"proposal_key": key, "target_range": rec["target_range"]},
            "vote": {"for": rec["vote_for"], "against": rec["vote_against"]}, "votes": votes, "dissents": rec["dissents"]}
    sep = actual_sep(meeting["meeting_end"]) if meeting.get("sep") else None
    if sep:
        med = {h: float(v) for h, v in sep["variables"][sep["fed_funds_variable"]]["median"].items() if v}
        pred["dots"] = {"median": med, "partial": "actual SEP medians (self-check)"}
    (run / "prediction.json").write_text(json.dumps(pred))
    (run / "chair" / "out").mkdir(parents=True, exist_ok=True)
    (run / "chair" / "out" / "comparison.json").write_text(json.dumps({"D33": {"proposal_key": key}, "D32": {"proposal_key": key}}))
    act_stmt = next(d / "items" / "fed_records" / f"statement-{meeting['meeting_end']}.md" for d in sorted(snap.SNAPSHOTS_DIR.iterdir())
                    if (d / "items" / "fed_records" / f"statement-{meeting['meeting_end']}.md").exists())
    (run / "statement" / "out").mkdir(parents=True, exist_ok=True)
    shutil.copy(act_stmt, run / "statement" / "out" / "statement.md")
    return run


def self_check(snapshot: str) -> list:
    """Problems found when the actual outcome is scored as a prediction (empty list = perfect)."""
    with tempfile.TemporaryDirectory() as tmp:
        return imperfections(score(snapshot, actual_as_prediction(snapshot, Path(tmp))))


def imperfections(r: dict) -> list:
    """Every way a score result falls short of perfect (used by the self-check and its tests)."""
    probs = []
    d, v, st = r["decision"], r["votes"], r.get("statement", {})
    if not (d["D33 right"] and d["D32 right"]):
        probs.append("decision not right")
    n = len(v["misses"])
    if n or v["model_brier"] not in (0, 0.0):
        probs.append(f"votes: misses {v['misses']}, Brier {v['model_brier']}")
    for t in TYPES:
        m = r["dissent_types"]["model"][t]["voter_and_lean"]
        if m["actual"] and m["recall"] != 1.0 or m["predicted"] and m["precision"] != 1.0:
            probs.append(f"{t} dissents not perfect: {m}")
    if st.get("word_similarity") != 1.0:
        probs.append(f"statement similarity {st.get('word_similarity')}")
    if st.get("changed_recall") not in (1.0, None) or st.get("changed_precision") not in (1.0, None):
        probs.append(f"changed sentences {st.get('changed_precision')} / {st.get('changed_recall')}")
    if r.get("dots") and any(e != 0 for e in r["dots"]["abs_error"].values()):
        probs.append(f"dots error {r['dots']['abs_error']}")
    return probs


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "self-check":
        problems = self_check(sys.argv[2])
        print(f"self-check {sys.argv[2]}: " + ("PERFECT" if not problems else "FAILED\n  " + "\n  ".join(problems)))
        sys.exit(1 if problems else 0)
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    res = score(sys.argv[1], Path(sys.argv[2]))
    md = markdown(res)
    if "--md" in sys.argv:
        Path(sys.argv[sys.argv.index("--md") + 1]).write_text(md)
    print(md)
    print(json.dumps(res, indent=1, default=str)[:3000])
