#!/usr/bin/env python3
"""Build the data file for the Shadow FOMC page (issue #10, D11). The page never changes per meeting;
adding a meeting's results means rerunning this script.

Usage:
    python3 scripts/build_artifact_data.py [--results <dir>] [--out <data.js>]
        defaults: results/ and artifact/data.js

Reads, for every results/<snapshot>/run-<n>/ that has prediction.json and run.json: the prediction, Chair
comparison, second calls, member reasoning, statement; plus results/<snapshot>/pooled-d35.json (or pools the
runs on the fly, D35/D36), the committee score when the actual outcome is in a later snapshot (else null:
the page shows "pending"), market pricing (D2), the memorization probe (D5), each cited item's source URL
from the snapshot manifest, and SPEC §10's limitations. Snapshots whose runs are `backtest` are backtests;
`prediction` / `rehearsal` runs are the headline, grouped by decision day with -early / -final variants.
"""

from __future__ import annotations

import difflib
import json
import re
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chair as chair_mod  # noqa: E402
import check_member_output as cmo  # noqa: E402
import market_pricing as mp  # noqa: E402
import grade_reasoning as gr  # noqa: E402
import pool_runs  # noqa: E402
import score_committee as sc  # noqa: E402
import scorer_lock  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402

ROOT = snap.REPO_ROOT
CITE_RE = re.compile(r"\[([a-z_]+:[^\]\s]+)\]")
# D45 (#20): the data and AI notice shown on the page's opening step; the README has the full version.
NOTICE = {
    "title": "Data and AI notice",
    "text": ("Everything marked Simulated (members' views, votes, the statement, dots) was written by AI "
             "(Claude, by Anthropic) and was never said by any Federal Reserve official. Inputs are public: Fed "
             "statements, minutes and speeches, government economic data as first released, and market "
             "odds copied by hand from news reports, frozen in dated snapshots before each meeting. Agent prompts and "
             "inputs were processed by Anthropic. This page stores nothing about you; its fonts load from Google, which sees your IP address. "
             "A class project, not investment advice."),
}
LABEL_RE = re.compile(r"\n*\**\s*Simulation — not statements by Federal Reserve officials\.?\s*\**\s*$")


def strip_label(text: str) -> str:
    return LABEL_RE.sub("", text.strip()).strip()


def manifest_index(snapshot: str) -> Dict[str, dict]:
    f = snap.SNAPSHOTS_DIR / snapshot / "manifest.json"
    if not f.exists():
        return {}
    return {i["id"]: {"url": i.get("source_url"), "title": i.get("title"), "published_at": i.get("published_at")}
            for i in json.loads(f.read_text())["items"]}


PARA = "¶"  # paragraph break token, so the redline keeps the statement's paragraphs


def word_diff(old: str, new: str) -> List[list]:
    tok = lambda t: re.sub(r"\n\s*\n", f" {PARA} ", t.strip()).split()  # noqa: E731
    a, b = tok(old), tok(new)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            out.append(["=", " ".join(a[i1:i2])])
        else:
            if i2 > i1:
                out.append(["-", " ".join(a[i1:i2])])
            if j2 > j1:
                out.append(["+", " ".join(b[j1:j2])])
    return out


def actual_statement(meeting_end: str) -> Optional[str]:
    for d in sorted(snap.SNAPSHOTS_DIR.iterdir()):
        f = d / "items" / "fed_records" / f"statement-{meeting_end}.md"
        if f.exists():
            return f.read_text().strip()
    return None


def load_json(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def run_record(run_dir: Path) -> dict:
    pred = json.loads((run_dir / "prediction.json").read_text())
    meta = json.loads((run_dir / "run.json").read_text())
    comp = load_json(run_dir / "chair" / "out" / "comparison.json") or {}
    d33, d32 = comp.get("D33", {}), comp.get("D32", {})
    members = []
    for name, v in pred["votes"].items():
        out = run_dir / "members" / name.split()[-1].lower() / "out"
        reasoning = strip_label((out / "reasoning.md").read_text()) if (out / "reasoning.md").exists() else ""
        members.append({"name": name, "vote": v.get("vote"), "how": v.get("how"), "preferred": v.get("preferred"),
                        "dissent_likelihood": v.get("dissent_likelihood"), "dissent": v.get("dissent"),
                        "reasoning": reasoning})
    st = run_dir / "statement" / "out" / "statement.md"
    return {"run": run_dir.name, "kind": meta.get("kind"), "mock": bool(meta.get("mock")),
            "code_version": meta.get("code_version"), "snapshot_hash": meta.get("snapshot_hash"),
            "assembled_at": meta.get("assembled_at"), "decision": pred["decision"], "vote": pred["vote"],
            "dissents": pred.get("dissents", []), "members": members,
            "chair": {"D33": d33.get("proposal_key"), "D33_how": d33.get("how"), "counts": d33.get("preference_counts"),
                      "D32": d32.get("proposal_key")},
            "second_calls": meta.get("second_calls", []), "dots": pred.get("dots"),
            "statement": strip_label(st.read_text()) if st.exists() else None,
            "tokens": (load_json(run_dir / "tokens.json") or {}).get("total")}


def pooled(snapshot: str, snap_dir: Path, run_dirs: List[Path]) -> Optional[dict]:
    stored = load_json(snap_dir / "pooled-d35.json")
    if stored:
        return stored
    files = [r / "chair" / "runs.json" for r in run_dirs if (r / "chair" / "runs.json").exists()]
    if not files:
        return None
    roster = json.loads((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records" / "roster.json").read_text())
    res = pool_runs.pool(snapshot, [chair_mod.load_round(f) for f in files], roster["chair"], mp.for_snapshot(snapshot))
    res["score"] = pool_runs.score(res)
    return res


def safe_score(snapshot: str, run_dir: Path) -> Optional[dict]:
    meeting = snap.load_meetings()[snapshot]
    if not sc.smr.actual(meeting["meeting_end"]):
        return None
    try:
        return sc.score(snapshot, run_dir)
    except (SystemExit, FileNotFoundError, KeyError) as e:
        return {"error": str(e)}


def meeting_record(snapshot: str, snap_dir: Path, results_dir: Path) -> Optional[dict]:
    run_dirs = sorted((d for d in snap_dir.glob("run-*") if (d / "prediction.json").exists() and (d / "run.json").exists()),
                      key=lambda d: int(d.name.split("-")[1]) if d.name.split("-")[1].isdigit() else 0)
    if not run_dirs:
        return None
    meetings = snap.load_meetings()
    m = meetings[snapshot]
    runs = [run_record(r) for r in run_dirs]
    sep = sc.actual_sep(m["meeting_end"]) if m.get("sep") else None
    for r in runs:
        if r["dots"]:
            r["dots"] = dict(r["dots"], partial=sc.dots_label(len(r["members"]), sep))  # D38: real participant count
    scores = {r.name: safe_score(snapshot, r) for r in run_dirs}
    cites = manifest_index(snapshot)
    _, prev_text = stmt.previous_statement(snapshot)
    prev_text = prev_text.strip()
    act = actual_statement(m["meeting_end"])
    first = runs[0]
    used = set()
    for r in runs:
        for mem in r["members"]:
            used.update(CITE_RE.findall(mem["reasoning"]))
    probe = load_json(results_dir / "memorization-probe" / m["meeting_end"] / "score.json")
    market = mp.latest(m["meeting_end"])
    kinds = {r["kind"] for r in runs}
    cutoffs = snap.compute_cutoffs(m)
    return {
        "snapshot": snapshot, "meeting_start": m["meeting_start"], "meeting_end": m["meeting_end"], "sep": m.get("sep", False),
        "variant": snapshot[len(m["meeting_end"]) + 1:] if snapshot != m["meeting_end"] else "",
        "role": "backtest" if kinds == {"backtest"} else "headline",
        "mock": any(r["mock"] for r in runs),
        "frozen": (snap.SNAPSHOTS_DIR / snapshot / snap.FROZEN).exists(),
        "cutoffs": {"fed_communication": cutoffs.fed_communication.isoformat(), "data": cutoffs.data.isoformat()},
        "runs": runs, "scores": scores, "pooled": pooled(snapshot, snap_dir, run_dirs),
        "statement": {"previous": prev_text, "simulated": first["statement"], "actual": act,
                      "diff_simulated": word_diff(prev_text, first["statement"]) if first["statement"] else None,
                      "diff_actual": word_diff(prev_text, act) if act else None},
        "market": market, "probe": probe,
        "citations": {k: cites[k] for k in sorted(used) if k in cites},
        "unresolved_citations": sorted(k for k in used if k not in cites),
    }


def limitations() -> List[str]:
    text = (ROOT / "SPEC.md").read_text()
    sec = text.split("## 10. Known limitations", 1)[1].split("\n## ", 1)[0]
    return [ln[2:].strip() for ln in sec.splitlines() if ln.startswith("- ")]


def variant_info(meetings: Dict[str, dict], day: Optional[str]) -> Dict[str, dict]:
    info = {}
    for n, m in meetings.items():
        if day and m["meeting_end"] == day:
            c = snap.compute_cutoffs(m)
            info[n[len(day) + 1:] or "main"] = {"snapshot": n, "meeting_start": m["meeting_start"], "sep": m.get("sep", False),
                                                "data_cutoff": c.data.isoformat(), "fed_communication_cutoff": c.fed_communication.isoformat(),
                                                "last_data_day": mp.last_data_day(n).isoformat(),
                                                "frozen": (snap.SNAPSHOTS_DIR / n / snap.FROZEN).exists()}
    return info


# ---------------------------------------------------------------- executive summary (all from data)

KEY_FINDING = "Speeches reveal what members want, but not when they'll dissent."


def repo_facts() -> dict:
    skills = sorted(p.parent.name for p in (ROOT / ".claude" / "skills").glob("*/SKILL.md"))
    members = [x for x in skills if x.startswith("member-")]
    spec = (ROOT / "SPEC.md").read_text()
    try:
        tests = unittest.TestLoader().discover(str(ROOT / "tests")).countTestCases()
    except Exception:  # noqa: BLE001 - a count is optional on the page
        tests = None
    pipeline = [p.stem for p in sorted((ROOT / "scripts").glob("collect_*.py"))] + \
        [n for n in ("build_digests", "verify_snapshot", "snapshot") if (ROOT / "scripts" / f"{n}.py").exists()]
    return {"skills_total": len(skills), "member_skills": len(members), "other_skills": [x for x in skills if x not in members],
            "tests": tests, "decisions": len(re.findall(r"^\| D\d+ \|", spec, re.M)), "pipeline": pipeline,
            "snapshots": len(snap.load_meetings())}


def sentence_edits(old_text: str, new_text: Optional[str], limit: int = 4) -> List[dict]:
    """Whole-sentence edits from the previous statement to the simulated one (replaced, removed, added)."""
    if not new_text:
        return []
    a, b = stmt.sentences(old_text), stmt.sentences(new_text)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        olds, news = a[i1:i2], b[j1:j2]
        for k in range(max(len(olds), len(news))):
            out.append({"from": olds[k] if k < len(olds) else "", "to": news[k] if k < len(news) else ""})
    return out[:limit]


def featured_example(rec: dict) -> dict:
    """A real example for each step of the flow, from one stored backtest run."""
    r = rec["runs"][0]
    sc_ = rec["scores"].get(r["run"]) or {}
    manifest = json.loads((snap.SNAPSHOTS_DIR / rec["snapshot"] / "manifest.json").read_text())["items"]
    types = {}
    for it in manifest:
        types[it["type"]] = types.get(it["type"], 0) + 1
    top = max(r["members"], key=lambda m: m["dissent_likelihood"] or 0)
    st = sc_.get("statement") or {}
    dec, votes = sc_.get("decision") or {}, sc_.get("votes") or {}
    act = sc_.get("actual") or {}
    return {
        "meeting_end": rec["meeting_end"], "snapshot": rec["snapshot"],
        "collect": {"items": len(manifest), "speeches": types.get("speech", 0) + types.get("testimony", 0) + types.get("essay", 0)
                    + types.get("dissent_statement", 0) + types.get("press_conference", 0),
                    "economic_series": types.get("economic_data", 0), "fed_records": sum(v for k, v in types.items() if k in
                    ("statement", "minutes", "sep", "vote_record", "implementation_note", "roster")),
                    "fed_communication_cutoff": rec["cutoffs"]["fed_communication"], "data_cutoff": rec["cutoffs"]["data"]},
        "members": {"counts": r["chair"]["counts"], "n": len(r["members"]),
                    "example": {"name": top["name"], "preferred": top["preferred"], "dissent_likelihood": top["dissent_likelihood"],
                                "proposal": r["chair"]["D33"]}},
        "chair": {"D33": r["chair"]["D33"], "how": r["chair"]["D33_how"], "D32": r["chair"]["D32"], "counts": r["chair"]["counts"]},
        "vote": {"for": r["vote"]["for"], "against": r["vote"]["against"],
                 "dissents": [{"name": x["name"], "preferred": x.get("preferred")} for x in r["dissents"]],
                 "second_calls": r["second_calls"]},
        "statement": {"edits": sentence_edits(rec["statement"]["previous"], rec["statement"]["simulated"]), "sentences_changed": len(st.get("sim_changed", [])),
                      "previous_sentences": st.get("previous_sentences")},
        "score": {"decision_right": dec.get("D33 right"), "actual": act, "market": dec.get("market"),
                  "votes_right": votes.get("members_right_on_actual_proposal"), "fed_changed": st.get("fed_changed"), "majority_right": votes.get("baseline1_right"),
                  "misses": votes.get("misses", []), "similarity": st.get("word_similarity"),
                  "false_dissents": sorted(set(votes.get("predicted_dissenters", [])) - set(act.get("dissenters", []))),
                  "missed_dissents": sorted(set(act.get("dissenters", [])) - set(votes.get("predicted_dissenters", []))),
                  "caught_dissents": sorted(set(act.get("dissenters", [])) & set(votes.get("predicted_dissenters", []))),
                  "copy_last": st.get("copy_last_baseline_similarity")},
    }


def stored_round_votes(snapshot: str) -> Optional[dict]:
    """Member votes on the actual proposal for the stored first round (batch outputs), with the majority baseline."""
    f = ROOT / "results" / "chair" / snapshot / "run-1" / "runs.json"
    rec = sc.smr.actual(snap.load_meetings()[snapshot]["meeting_end"])
    if not f.exists() or not rec:
        return None
    key, act = sc.smr.key_for(rec["change"]), {d["name"] for d in rec["dissents"]}
    first = chair_mod.load_round(f)
    model = sum(cmo.vote_on(m["pred"], key) == ("no" if n in act else "yes") for n, m in first.items())
    return {"n": len(first), "model": model, "majority": sum(n not in act for n in first)}


def long_date(iso: str) -> str:
    d = datetime.strptime(iso, "%Y-%m-%d")
    return f"{d:%B} {d.day}, {d.year}"


def month(iso: str) -> str:
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%B")


def dots_mean(dd: dict) -> tuple:
    """Average miss of the simulated median and of the repeat-last-projections baseline, over the years both have."""
    hs = [h for h in dd["abs_error"] if h in dd["baseline_abs_error"]]
    return (sum(dd["abs_error"][h] for h in hs) / len(hs), sum(dd["baseline_abs_error"][h] for h in hs) / len(hs)) if hs else (0.0, 0.0)


def summary_cards(backtests: List[dict], headline: dict) -> List[dict]:
    scored = [(b, b["scores"].get(b["runs"][0]["run"])) for b in backtests]
    scored = [(b, s) for b, s in scored if s and not s.get("error")]
    n = len(scored)
    cards = []
    if n:
        def official_right(b, s):
            ps = (b.get("pooled") or {}).get("score") or {}
            return ps["decision_right"] if ps.get("available") else s["decision"]["D33 right"]
        model = sum(official_right(b, s) for b, s in scored)
        market = sum(bool(s["decision"].get("market") and s["decision"]["market"]["right"]) for _, s in scored)
        nochange = sum(s["decision"]["baseline right"] for _, s in scored)
        best_name, best = max((("market pricing", market), ("no change", nochange)), key=lambda x: x[1])
        verdict = (f"Right at {model} of {n} meetings, but so was {best_name}: no edge over the market yet." if model == best else
                   f"Beat the best baseline ({best_name}, {best} of {n})." if model > best else
                   f"Behind {best_name} ({best} of {n}).")
        cards.append({"key": "rate", "title": "Rate decision", "tone": "tie" if model == best else ("ahead" if model > best else "behind"),
                      "model": f"{model} of {n} right",
                      "baseline": f"market pricing {market} of {n}; no change {nochange} of {n}", "verdict": verdict,
                      "detail": [f"{b['meeting_end']}: {s['decision']['D33 (official)']} vs actual {s['actual']['decision']}" for b, s in scored]})
        stored = [x for x in (stored_round_votes(b["snapshot"]) for b, _ in scored) if x]
        fm = sum(int(s["votes"]["members_right_on_actual_proposal"].split()[0]) for _, s in scored)
        fb = sum(int(s["votes"]["baseline1_right"].split()[0]) for _, s in scored)
        fn = sum(int(s["votes"]["members_right_on_actual_proposal"].split()[-1]) for _, s in scored)
        sm, sb, sn = (sum(x[k] for x in stored) for k in ("model", "majority", "n")) if stored else (None, None, None)
        actual_d = sum(len(s["actual"]["dissenters"]) for _, s in scored)
        caught = sum(len(set(s["actual"]["dissenters"]) & set(s["votes"]["predicted_dissenters"])) for _, s in scored)
        rel = lambda a, b: "beats" if a > b else ("ties" if a == b else "trails")  # noqa: E731
        hit = sorted({n.split()[-1] for _, s in scored for n in set(s["actual"]["dissenters"]) & set(s["votes"]["predicted_dissenters"])})
        missed = sorted({n.split()[-1] for _, s in scored for n in set(s["actual"]["dissenters"]) - set(s["votes"]["predicted_dissenters"])})
        false = sorted({n.split()[-1] for _, s in scored for n in set(s["votes"]["predicted_dissenters"]) - set(s["actual"]["dissenters"])})
        verdict = (f"Fresh runs: {fm} of {fn} votes right, " + ("the same as" if fm == fb else "more than" if fm > fb else "fewer than")
                   + f" 'everyone votes with the majority' ({fb}). "
                   + (f"First batch: {sm} vs {sb}, " + ("baseline ahead. " if sb > sm else "simulation ahead. " if sm > sb else "a tie. ") if stored else "")
                   + (f"Named {len(hit)} of {actual_d} real dissenters" if actual_d else "No real dissents")
                   + (f", missed {len(missed)}" if missed else "") + (f", and named {len(false)} member{'s' if len(false) > 1 else ''} who didn't dissent" if false else "")
                   + ". The walkthrough shows who.")
        cards.append({"key": "votes", "title": "Votes and dissents",
                      "tone": "behind" if fm < fb else ("mixed" if stored and sb > sm else "tie" if fm == fb else "ahead"),
                      "model": f"{fm} of {fn} votes right across both meetings; {caught} of {actual_d} real dissenters named",
                      "baseline": f"everyone votes with the majority: {fb} of {fn}" + (f" (first batch: simulation {sm} vs baseline {sb} of {sn})" if stored else ""),
                      "verdict": verdict, "detail": [f"{b['meeting_end']}: simulated votes that differed from the actual votes: "
                                 f"{', '.join('the simulated ' + n.split()[-1] for n in s['votes']['misses']) or 'none'}" for b, s in scored]})
        sts = [(b, s["statement"]) for b, s in scored if "word_similarity" in s.get("statement", {})]
        if sts:
            all_beat = all(x["word_similarity"] > x["copy_last_baseline_similarity"] for _, x in sts)
            precise = all(x["changed_precision"] in (1.0, None) for _, x in sts)
            cards.append({"key": "statement", "title": "Statement", "tone": "ahead" if all_beat else "behind", "model": "similarity " + " · ".join(f"{month(b['meeting_end'])} {x['word_similarity']}" for b, x in sts),
                          "baseline": "copy last " + " · ".join(f"{month(b['meeting_end'])} {x['copy_last_baseline_similarity']}" for b, x in sts),
                          "verdict": ("Beats copy-last at every meeting" if all_beat else "Does not beat copy-last at every meeting")
                          + (", changing only sentences the Fed also changed." if precise else "."),
                          "detail": [f"{b['meeting_end']}: {x['word_similarity']} vs {x['copy_last_baseline_similarity']}; changed sentences "
                                     f"precision {x['changed_precision']}, recall {x['changed_recall']}" for b, x in sts]})
        dots = [(b, s["dots"]) for b, s in scored if s.get("dots")]
        if dots:
            won = [h for _, dd in dots for h, e in dd["abs_error"].items() if h in dd["baseline_abs_error"] and e < dd["baseline_abs_error"][h]]
            lost = [h for _, dd in dots for h, e in dd["abs_error"].items() if h in dd["baseline_abs_error"] and e > dd["baseline_abs_error"][h]]
            total = sum(len([h for h in dd["abs_error"] if h in dd["baseline_abs_error"]]) for _, dd in dots)
            cards.append({"key": "dots", "title": "Rate projections (dots)",
                          "tone": "mixed" if won and lost else ("ahead" if won else "behind"),
                          "model": f"{', '.join(month(b['meeting_end']) for b, _ in dots)} only: closer on {len(won)} of {total} years; average miss "
                                   + " · ".join(f"{dots_mean(dd)[0]:.3f} vs {dots_mean(dd)[1]:.3f} points" for _, dd in dots),
                          "baseline": "repeat the last projections", "partial": dots[0][1]["note"] + "; only the 12 voters are simulated, but every participant submits a forecast",
                          "verdict": (f"Mixed: closer for {', '.join(won) or 'none'}; further for {', '.join(lost) or 'none'}"
                                      + (", and slightly worse on average." if any(dots_mean(dd)[0] > dots_mean(dd)[1] for _, dd in dots) else ".") if won and lost else
                                      "Closer at every horizon." if won and not lost else "Not closer at any horizon."),
                          "detail": [f"{b['meeting_end']}: median {dd['simulated_median']} vs actual {dd['actual_median']}" for b, dd in dots]})
    runs = headline.get("runs_by_variant") or {}
    if runs:
        v = "final" if "final" in runs else sorted(runs)[0]
        P = runs[v].get("pooled") or {}
        ps = P.get("score") or {}
        cards.insert(0, {"key": "december", "title": "Official prediction" if v == "final" else "Early prediction (official one comes from the final runs)",
                      "meeting_end": headline["meeting_end"], "status": "ready",
                      "tone": "pending" if not ps.get("available") else ("ahead" if ps["decision_right"] else "behind"),
                      "model": f"{opt_text(P.get('decision')).capitalize()} ({v} runs: {P.get('pooled_counts', {}).get(P.get('decision'), '?')} of {P.get('preferences_pooled', '?')} simulated member preferences were for it)",
                      "baseline": "scored after the decision" if not ps.get("available") else f"actual {ps['actual_decision']}",
                      "verdict": ("Prediction committed; score pending." if not ps.get("available") else
                                  ("Right." if ps["decision_right"] else "Wrong.")), "mock": bool(runs[v].get("mock"))})
    else:
        cards.insert(0, {"key": "december", "title": "Headline prediction", "meeting_end": headline.get("meeting_end"), "status": "pending", "tone": "pending",
                      "model": "Not made yet", "baseline": "", "verdict": f"The prediction has not been made yet. It will be committed before the 2 p.m. ET announcement on {long_date(headline.get('meeting_end'))}, then scored." if headline.get("meeting_end") else "Not made yet."})
    return cards


OPT_TEXT = {"lower_50": "a 1/2-point cut", "lower_25": "a 1/4-point cut", "hold": "a hold", "raise_25": "a 1/4-point rise",
            "raise_50": "a 1/2-point rise"}


def opt_text(k) -> str:
    return OPT_TEXT.get(k, str(k))


def surname(name: str) -> str:
    return name.split()[-1]


def names(ns: List[str], simulated: bool) -> str:
    """D39: agents are 'the simulated [Name]'; real officials are named plainly (in Actual segments only)."""
    xs = [("the simulated " if simulated else "") + surname(n) for n in ns]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1] if xs else "no one"


def change_key(change) -> str:
    return sc.smr.key_for(change)


def flow_steps(f: dict, rec: dict) -> List[dict]:
    """The six how-it-works steps, each with labeled example segments (D39): Inputs, Simulated, Actual."""
    c, m, ch, v, st, scr = f["collect"], f["members"], f["chair"], f["vote"], f["statement"], f["score"]
    actual = sc.smr.actual(rec["meeting_end"])
    act_d = actual["dissents"] if actual else []
    act_key = change_key(actual["change"]) if actual else None
    counts = lambda cs: ", ".join(f"{n} {'member preferred' if n == 1 else 'members preferred'} {opt_text(k)}"  # noqa: E731
                                  for k, n in cs.items() if n)
    ex = m["example"]
    ex_actual = next((d for d in act_d if d["name"] == ex["name"]), None)
    dissent_pref = lambda d: opt_text(change_key(d.get("preferred_change", 0)))  # noqa: E731
    long_ = lambda iso: (datetime.fromisoformat(iso) - __import__("datetime").timedelta(seconds=1)).strftime("%B %-d, %Y")  # noqa: E731
    steps = [
        {"name": "Collect", "tag": "frozen, dated public inputs",
         "text": "Only public material published before the meeting's cutoff goes in: Fed records, members' speeches and votes, and "
                 "economic data as first released. The bundle is then frozen so nothing can change.",
         "segments": [{"label": "Inputs", "text": f"{c['items']} items: {c['speeches']} speeches and other remarks by members, "
                       f"{c['fed_records']} Fed records and {c['economic_series']} economic data series. Members' own words stop at "
                       f"{long_(c['fed_communication_cutoff'])}; data stops at {long_(c['data_cutoff'])}."}]},
        {"name": "Members", "tag": f"{m['n']} AI members",
         "text": "Each member is an AI skill built from that official's public record. It reads the bundle and gives a view of the economy, "
                 "the rate move it prefers, a rule for how it would vote on each option, and its odds of dissenting.",
         "segments": [{"label": "Simulated", "text": f"{counts(m['counts'])}. The simulated {surname(ex['name'])} preferred "
                       f"{opt_text(ex['preferred'])} and put the odds of dissenting against {opt_text(ex['proposal'])} at "
                       f"{ex['dissent_likelihood']}%."}]
         + ([{"label": "Actual", "text": (f"{surname(ex['name'])} dissented, preferring {dissent_pref(ex_actual)}." if ex_actual else
                                          f"{surname(ex['name'])} voted with the majority.")
              + " Members who don't dissent don't publish a preference."}] if actual else [])},
        {"name": "Chair", "tag": "majority of preferences (D33)",
         "text": "The proposal is the option most members prefer; a tie goes to the Chair. It is computed, not written by a model.",
         "segments": [{"label": "Simulated", "text": f"{counts(ch['counts'])}, so the simulated proposal was {opt_text(ch['D33'])} "
                       f"({ch['how']}). The older \"broadest support\" rule (D32) would have proposed {opt_text(ch['D32'])}."}]
         + ([{"label": "Actual", "text": f"The Committee decided on {opt_text(act_key)}."}] if actual else [])},
        {"name": "Vote", "tag": "rules decide; unclear members get a second call",
         "text": "Each member votes by its own rule. A member whose rule is unclear on the proposal is asked again.",
         "segments": [{"label": "Simulated", "text": f"{v['for']}–{v['against']}, " + (f"{names([d['name'] for d in v['dissents']], True)} dissent." if v["dissents"]
                       else "no dissents.") + (f" Second calls went to {names(v['second_calls'], True)}." if v["second_calls"] else "")}]
         + ([{"label": "Actual", "text": f"{actual['vote_for']}–{actual['vote_against']}, " +
              (f"{names([d['name'] for d in act_d], False)} dissent, preferring {dissent_pref(act_d[0])}." if act_d else "no dissents.")}] if actual else [])},
        {"name": "Statement", "tag": "edits the last statement",
         "text": "Like the real Committee, the writer edits the previous statement for the decision and any dissents instead of starting over.",
         "segments": [{"label": "Simulated", "text": f"changed {st['sentences_changed']} of {st['previous_sentences']} sentences from the previous statement"
                       + (" and added new text" if any(not e["from"] for e in st["edits"]) else "") + ":", "edits": st["edits"]}]
         + ([{"label": "Actual", "text": f"the Fed changed {len(scr.get('fed_changed') or [])} of {st['previous_sentences']} sentences:",
              "edits": sentence_edits(rec["statement"]["previous"], rec["statement"]["actual"])}] if rec["statement"].get("actual") else [])},
        {"name": "Score", "tag": "vs. market, copy-last, majority",
         "text": "After the meeting, every prediction is graded against what actually happened and against simple baselines anyone could produce.",
         "segments": [{"label": "Simulated", "text": f"{opt_text(ch['D33'])}, {v['for']}–{v['against']}: decision {'right' if scr['decision_right'] else 'wrong'}; "
                       f"{scr['votes_right']} member votes right (majority baseline {scr['majority_right']}); statement similarity "
                       f"{scr['similarity']} (copying the last statement: {scr['copy_last']})."}]
         + ([{"label": "Actual", "text": f"{opt_text(act_key)}, {actual['vote_for']}–{actual['vote_against']}"
              + (f", {names([d['name'] for d in act_d], False)} dissent" if act_d else "") + "."
              + (f" Market pricing gave this outcome {scr['market']['probability_on_actual']}%." if scr.get("market") else "")}] if actual else [])},
    ]
    return steps


def key_finding_segments(f: dict) -> List[dict]:
    sc_ = f.get("score", {})
    fd, md = sc_.get("false_dissents", []), sc_.get("missed_dissents", [])
    if not (fd or md):
        return []
    sim = []
    if fd:
        sim.append(f"{names(fd, True)} {'dissents' if len(fd) == 1 else 'dissent'}")
    if md:
        sim.append(f"{names(md, True)} {'does' if len(md) == 1 else 'do'} not")
    act = []
    if md:
        act.append(f"{names(md, False)} {'dissents' if len(md) == 1 else 'dissent'}")
    if fd:
        act.append(f"{names(fd, False)} {'does' if len(fd) == 1 else 'do'} not")
    return [{"label": "Simulated", "text": " and ".join(sim) + "."}, {"label": "Actual", "text": " and ".join(act) + "."}]


# ---------------------------------------------------------------- interactive explainer (D40)

LEAN = {"lower_50": 0, "lower_25": 1, "hold": 2, "raise_25": 3, "raise_50": 4}
GROUPS = [("remarks", "Members' speeches and statements", ("speech", "testimony", "essay", "dissent_statement", "press_conference")),
          ("fed", "Fed records", ("statement", "minutes", "sep", "vote_record", "implementation_note", "roster")),
          ("data", "Economic data", ("economic_data",))]


def policy_view(reasoning: str, limit: int = 2) -> str:
    """The first sentences of a member's policy go-round (citations kept as [ids])."""
    parts = re.split(r"\n#+\s*([^\n]*)\n", "\n" + reasoning)
    chunks = {parts[i].lower(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    body = next((v for k, v in chunks.items() if "policy" in k), None) or next(iter(chunks.values()), reasoning)
    para = next((x for x in body.strip().split("\n\n") if x.strip()), "")
    sents = re.split(r"(?<=[.!?])(?:\s+\[[^\]]+\])*\s+(?=[A-Z])", para.strip())
    out = " ".join(sents[:limit]).strip()
    tail = re.match(r"((?:\s*\[[^\]]+\])*)", para.strip()[len(out):])
    return (out + (tail.group(1) if tail else "")).strip()


def short_date(iso: str) -> str:
    d = datetime.fromisoformat(iso[:10])
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def dot_plot_block(rec: dict, scored: bool) -> dict:
    """D42 (display only; no numbers or scoring change): the simulated voters' dots next to the Fed's actual
    dots for this meeting, or, when the Fed publishes none at this meeting (or hasn't yet), next to the most
    recent official dot plot from before it, marked not scored. Actual dots are anonymous counts only."""
    r = rec["runs"][0]
    sim = (r.get("dots") or {}).get("by_member") or {}
    actual = sc.actual_sep(rec["meeting_end"]) if rec["sep"] else None
    ref = actual or sc.snapshot_sep(rec["snapshot"])
    year = int(rec["meeting_end"][:4])
    keep = lambda h: h == "Longer run" or (h.isdigit() and year <= int(h) <= year + 2)  # noqa: E731
    horizons = [h for h in (ref or {}).get("horizons", []) if keep(h)] or sorted({h for d in sim.values() for h in d if keep(h)})
    order = json.loads((snap.SNAPSHOTS_DIR / rec["snapshot"] / "items" / "fed_records" / "roster.json").read_text()).get("voters", [])
    rank = {n: i for i, n in enumerate(order)}
    members = [{"surname": surname(n), "dots": {h: d[h] for h in horizons if isinstance(d.get(h), (int, float))}}
               for n, d in sorted(sim.items(), key=lambda x: rank.get(x[0], 99))]
    official = None
    if ref:
        med = ref["variables"][ref["fed_funds_variable"]]["median"]
        official = {"meeting": ref["meeting"], "n": sc.sep_participants(ref),
                    "dots": {h: sorted(([float(v), c] for v, c in ref["dots"].get(h, {}).items()), reverse=True) for h in horizons},
                    "count": {h: (ref.get("participants_per_horizon") or {}).get(h) for h in horizons},
                    "median": {h: float(med[h]) for h in horizons if med.get(h)}}
    n_sim = len(members)
    if actual:
        off_label, off_kind = f"Actual ({official['n']} participants)", "actual"
    elif official:
        off_label = (f"Most recent official dot plot ({short_date(official['meeting'])}); "
                     + ("the Fed doesn't publish one at this meeting." if not rec["sep"] else "this meeting's plot is published with the decision."))
        off_kind = "reference"
    else:
        off_label, off_kind = "No official dot plot available before this meeting.", "none"
    if scored:
        caption = (f"Partial comparison: {r['dots']['partial']}. Medians are not like for like. "
                   "The scoring step grades the simulated median against the actual one.")
    elif off_kind == "reference" and not rec["sep"]:
        caption = (f"Not scored: the Fed published no dot plot at this meeting, so the {short_date(official['meeting'])} plot is shown for reference only."
                   + ("" if n_sim else " The simulated members submit dots only at meetings with a dot plot, so this run has none."))
    else:
        caption = "Not scored yet: the actual dot plot for this meeting is not out yet."
    score_note = ("The last score row grades the [[dotplot|dot plot]] shown above." if scored else
                  "The [[dotplot|dot plot]] above is scored after the decision against the Fed's new plot (partial: only the 12 voters "
                  "are simulated, but about 18 people submit dots)." if rec["sep"] else
                  "The [[dotplot|dot plot]] above is for comparison only: the Fed publishes no new plot at this meeting.")
    return {"horizons": horizons, "scored": scored, "official_kind": off_kind, "score_note": score_note,
            "sim_label": f"Simulated ({n_sim} voters)" if n_sim else "Simulated (no dots at this meeting)",
            "official_label": off_label, "caption": caption,
            "simulated": {"members": members, "median": {h: v for h, v in ((r.get("dots") or {}).get("median") or {}).items() if h in horizons}} if n_sim else None,
            "official": official}


def pending_scorecard(rec: dict) -> List[dict]:
    """D47 (#23): before the decision, what will be compared: the simulated answer beside each baseline,
    with the actual column left for decision day. Only values known now; nothing is scored."""
    import statistics
    r = rec["runs"][0]
    P = rec.get("pooled") or {}
    key = P.get("decision") or (r.get("decision") or {}).get("proposal_key")
    market = rec.get("market")
    rows = [{"label": "Rate decision", "simulated": opt_text(key).capitalize(),
             "baselines": ([f"Market odds: {opt_text(market['most_likely'])} ({market['probabilities'][market['most_likely']]:g}%)"] if market else [])
             + ["No change: a hold"]}]
    sim_d = sorted({d["name"] for x in rec["runs"] for d in x.get("dissents", [])})
    last = sorted({d["name"] for d in sc.last_meeting_dissents(rec["snapshot"])})
    rows.append({"label": "Vote and dissents",
                 "simulated": f"{r['vote']['for']}–{r['vote']['against']}, " + (f"{names(sim_d, True)} dissent" if sim_d else "no dissents"),
                 "baselines": ["Everyone votes with the majority: no dissents",
                               "Last meeting's dissenters dissent again: " + (names(last, False) if last else "none")]})
    prev = (rec.get("statement") or {}).get("previous")
    simulated = (rec.get("statement") or {}).get("simulated")
    if prev and simulated:
        n_prev = len(stmt.sentences(prev))
        changed = len(sentence_edits(prev, simulated, limit=999))
        rows.append({"label": "Statement", "simulated": f"Edits {changed} sentences of the last statement ({n_prev} sentences)",
                     "baselines": ["Copy the last statement unchanged"]})
    if rec.get("sep") and r.get("dots"):
        by = (r["dots"] or {}).get("by_member") or {}
        year = rec["meeting_end"][:4]
        vals = [v.get(year) for v in by.values() if isinstance(v.get(year), (int, float))]
        prior = sc.snapshot_sep(rec["snapshot"])
        pm = (prior["variables"][prior["fed_funds_variable"]]["median"].get(year) if prior else None)
        if vals:
            rows.append({"label": f"Dot plot, end of {year}", "simulated": f"Middle forecast {statistics.median(vals):.1f}% (12 voters; the Fed rounds to one decimal)",
                         "baselines": [f"Repeat the last projections: {float(pm):g}%"] if pm else []})
    return rows


def explainer_meeting(rec: dict) -> dict:
    r = rec["runs"][0]
    sc_ = rec["scores"].get(r["run"]) or {}
    act = sc_.get("actual") if not sc_.get("error") else None
    actual_rec = sc.smr.actual(rec["meeting_end"]) if act else None
    manifest = json.loads((snap.SNAPSHOTS_DIR / rec["snapshot"] / "manifest.json").read_text())["items"]
    cites = manifest_index(rec["snapshot"])
    last_day = lambda iso: (datetime.fromisoformat(iso) - __import__("datetime").timedelta(seconds=1)).date().isoformat()  # noqa: E731
    groups, cards = [], []
    for key, label, types in GROUPS:
        items = sorted((i for i in manifest if i["type"] in types), key=lambda i: i.get("published_at") or "", reverse=True)
        groups.append({"key": key, "label": label, "count": len(items)})
        cards += [{"group": key, "title": i["title"], "date": (i.get("published_at") or "")[:10], "url": i.get("source_url")} for i in items[:3]]
    fed_cut, data_cut = last_day(rec["cutoffs"]["fed_communication"]), last_day(rec["cutoffs"]["data"])
    roster_chair = json.loads((snap.SNAPSHOTS_DIR / rec["snapshot"] / "items" / "fed_records" / "roster.json").read_text()).get("chair")
    actual_d = set(act["dissenters"]) if act else set()
    act_pref = {d["name"]: opt_text(change_key(d.get("preferred_change", 0))) for d in (actual_rec or {}).get("dissents", [])}
    order = json.loads((snap.SNAPSHOTS_DIR / rec["snapshot"] / "items" / "fed_records" / "roster.json").read_text()).get("voters", [])
    rank = {n: i for i, n in enumerate(order)}
    seats = []
    for m in sorted(r["members"], key=lambda x: rank.get(x["name"], 99)):
        view = policy_view(m["reasoning"])
        ids = list(dict.fromkeys(CITE_RE.findall(view) + CITE_RE.findall(m["reasoning"])))[:3]
        seats.append({"name": m["name"], "surname": surname(m["name"]), "chair": m["name"] == roster_chair,
                      "preferred": m["preferred"], "lean": LEAN.get(m["preferred"], 2), "odds": m["dissent_likelihood"],
                      "vote": "dissent" if m["vote"] == "no" else "yes", "second_call": m["name"] in r["second_calls"],
                      "view": view, "sources": [{"id": i, **(cites.get(i) or {})} for i in ids],
                      "actual_vote": None if not act else ("dissent" if m["name"] in actual_d else "yes"),
                      "actual_dissent_wanted": act_pref.get(m["name"])})
    sim_d = [d["name"] for d in r["dissents"]]
    matches = [s_["surname"] for s_ in seats if s_["actual_vote"] and s_["actual_vote"] == s_["vote"]]
    misses = [s_["surname"] for s_ in seats if s_["actual_vote"] and s_["actual_vote"] != s_["vote"]]
    counts = {k: v for k, v in (r["chair"]["counts"] or {}).items() if v}
    st = sc_.get("statement") if sc_ and not sc_.get("error") else None
    dec = sc_.get("decision") if act else None
    votes = sc_.get("votes") if act else None
    rows = []
    rows.append({"key": "decision", "label": "Rate decision", "simulated": opt_text(r["chair"]["D33"]),
                 "actual": opt_text(act["decision"]) if act else None,
                 "baselines": ([{"name": "Market pricing", "value": opt_text(dec["market"]["most_likely"]), "right": dec["market"]["right"],
                                 "note": f"{dec['market']['probability_on_actual']}% on the actual outcome"}] if dec and dec.get("market") else [])
                 + ([{"name": "No change", "value": "a hold", "right": dec["baseline right"]}] if dec else []),
                 "right": dec["D33 right"] if dec else None,
                 "verdict": None if not dec else ("Simulated call matches the actual decision" + (", and so does market pricing." if dec.get("market") and dec["market"]["right"] else ".")
                                                  if dec["D33 right"] else "Simulated call misses the actual decision.")})
    if votes:
        n = int(votes["members_right_on_actual_proposal"].split()[-1])
        mv, b1, b2 = (int(votes[k].split()[0]) for k in ("members_right_on_actual_proposal", "baseline1_right", "baseline2_right"))
        rows.append({"key": "votes", "label": f"Member votes right, out of {n}", "max": n, "simulated": mv,
                     "baselines": [{"name": "Everyone votes with the majority", "value": b1}, {"name": "Last meeting's dissenters dissent again", "value": b2}],
                     "verdict": ("Simulated votes beat both baselines." if mv > max(b1, b2) else
                                 "Simulated votes tie the best baseline." if mv == max(b1, b2) else "A simple baseline gets more votes right.")})
        rows.append({"key": "brier", "label": "Dissent-odds error: how far the simulated chances of voting no were from what happened (0 is perfect; always guessing 50% scores 0.25)", "max": 0.25, "simulated": votes["model_brier"],
                     "baselines": [{"name": "Everyone votes with the majority", "value": votes["baseline1_brier"]}, {"name": "Last meeting's dissenters dissent again", "value": votes["baseline2_brier"]}],
                     "verdict": (("Simulated dissent odds are slightly closer than both baselines (a small margin)." if min(votes["baseline1_brier"], votes["baseline2_brier"]) - votes["model_brier"] < 0.02
                                  else "Simulated dissent odds are clearly closer than both baselines.") if votes["model_brier"] < min(votes["baseline1_brier"], votes["baseline2_brier"])
                                 else "A baseline's dissent odds are as close or closer.")})
    if st and "word_similarity" in st:
        rows.append({"key": "statement", "label": "Statement: share of words matching the actual statement, in order (0 to 1, higher is better)", "max": 1, "simulated": st["word_similarity"],
                     "baselines": [{"name": "Copy the last statement", "value": st["copy_last_baseline_similarity"]}],
                     "verdict": ("Simulated statement is closer than copying the last one." if st["word_similarity"] > st["copy_last_baseline_similarity"]
                                 else "Copying the last statement is as close or closer.")})
    dd = sc_.get("dots") if act else None
    if dd:
        common = [h for h in dd["abs_error"] if h in dd["baseline_abs_error"]]
        me = round(sum(dd["abs_error"][h] for h in common) / len(common), 3)
        be = round(sum(dd["baseline_abs_error"][h] for h in common) / len(common), 3)
        rows.append({"key": "dots", "label": "Dot plot: average miss of the middle forecast, in percentage points (lower is better)", "max": max(me, be, 0.01) * 1.5,
                     "simulated": me, "baselines": [{"name": "Repeat the last projections", "value": be}], "note": dd["note"] + "; only the 12 voters are simulated, but every participant submits a forecast",
                     "verdict": "Simulated dots are closer on average." if me < be else "Repeating the last projections is as close or closer on average."})
    exp = {"cards": cards, "groups": groups, "total": len(manifest), "fed_cut": fed_cut, "data_cut": data_cut,
           "snapshot": rec["snapshot"], "frozen": rec["frozen"], "seats": seats, "counts": counts,
           "proposal": r["chair"]["D33"], "how": r["chair"]["D33_how"], "d32": r["chair"]["D32"], "chair": roster_chair,
           "vote": {"for": r["vote"]["for"], "against": r["vote"]["against"], "dissenters": [surname(n) for n in sim_d],
                    "second_calls": [surname(n) for n in r["second_calls"]]},
           "actual_vote": {"decision": act["decision"], "for": int(act["vote"].split("-")[0]), "against": int(act["vote"].split("-")[1]),
                           "dissenters": [surname(n) for n in act["dissenters"]]} if act else None,
           "matches": matches, "misses": misses, "statement": {"diff_simulated": rec["statement"]["diff_simulated"],
                                                               "diff_actual": rec["statement"]["diff_actual"]},
           "score_rows": rows,
           "pending_scorecard": pending_scorecard(rec) if not act else [],
           "dot_plot": dot_plot_block(rec, scored=bool(dd)),
           "citations": {i: cites[i] for st_ in seats for i in CITE_RE.findall(st_["view"]) if i in cites}}
    tally_txt = ", ".join(f"{v} preferred {opt_text(k)}" for k, v in counts.items())
    exp["segments"] = {
        "inputs": [{"label": "Inputs", "text": f"{len(manifest)} public items, all published before the cutoffs: members' words through {long_date(fed_cut)}, "
                    f"Fed records and data through {long_date(data_cut)}. " + ("The bundle was then frozen, so it cannot change." if rec["frozen"] else
                    "Every item was checked against the cutoffs; this backtest bundle has not been formally frozen yet.")}],
        "committee": [{"label": "Simulated", "text": f"Each seat is a simulated member reading the same snapshot. {tally_txt}. Seat colors run from dovish (cuts) to hawkish (rises)."}],
        "tally": [{"label": "Simulated", "text": f"{tally_txt}, so the majority rule proposes {opt_text(r['chair']['D33'])} ({how_plain(r['chair']['D33_how'])}). "
                   f"An older rule we dropped (pick the option the fewest members would vote against) would have proposed {opt_text(r['chair']['D32'])}."
                   + (" The majority rule was adopted after the older one got a past meeting wrong, so past meetings aren't a fair test of it; "
                      "the live prediction is." if rec.get("role") == "backtest" else "")}]
        + ([{"label": "Actual", "text": f"The Committee decided on {opt_text(act['decision'])}."}] if act else []),
        "vote": [{"label": "Simulated", "text": f"{r['vote']['for']}–{r['vote']['against']}, " + (f"{names(sim_d, True)} dissent." if sim_d else "no dissents.")
                  + (f" Second calls went to {names(r['second_calls'], True)}." if r["second_calls"] else "")}]
        + ([{"label": "Actual", "text": f"{act['vote'].replace('-', '–')}, " + (f"{names(act['dissenters'], False)} dissent." if act["dissenters"] else "no dissents.")
             + f" {len(matches)} of {len(seats)} simulated votes match the actual votes."}] if act else []),
        "statement": [{"label": "Simulated", "text": "An AI statement writer edited the previous statement for the simulated decision and dissents."}]
        + ([{"label": "Actual", "text": "The Fed's own edits to the same previous statement are one click away."}] if rec["statement"].get("actual") else []),
        "score": ([{"label": "How it's graded", "text": "Graded against the actual outcome and these simple [[baseline|baselines]]: market pricing, no change, "
                    "everyone votes with the majority, last meeting's dissenters dissent again, copy the last statement" + (", repeat the last projections." if dd else ".")}] if act else [{"label": "Simulated", "text": "Committed before the decision; scores appear after it."}]),
    }
    return exp


HOW_PLAIN = {"absolute majority": "more than half wanted it", "pooled absolute majority": "more than half wanted it",
             "tie broken by the Chair": "a tie, broken by the Chair's own preference"}


def how_plain(how: str) -> str:
    return HOW_PLAIN.get(how, how)


def rate_range(r) -> str:
    return f"{stmt.fed_rate(r[0])} to {stmt.fed_rate(r[1])} percent ({r[0]:g}%–{r[1]:g}%)" if r else "—"


def question_block(rec: dict) -> dict:
    """D41 step 1: what the committee was deciding and what markets expected (real data, labeled)."""
    recs = sorted((snap.SNAPSHOTS_DIR / rec["snapshot"] / "items" / "fed_records").glob("vote-record-*.json"))
    prev = json.loads(recs[-1].read_text()) if recs else None
    # An early run is shown the pricing it could have seen (as of its own cutoff), not a later row.
    early_cut = snap.load_meetings()[rec["snapshot"]].get("data_cutoff") == "blackout"
    mk = mp.for_snapshot(rec["snapshot"]) if early_cut else mp.latest(rec["meeting_end"])
    q = {"range_before": prev["target_range"] if prev else None, "range_text": rate_range(prev["target_range"]) if prev else "—",
         "prev": {"meeting": prev["meeting"], "decision": change_key(prev["change"]), "vote": f"{prev['vote_for']}–{prev['vote_against']}",
                  "dissents": len(prev["dissents"])} if prev else None,
         "options": ["lower_25", "hold", "raise_25"],
         "market": {"probabilities": mk["probabilities"], "most_likely": mk["most_likely"], "as_of": mk["as_of_date"], "source": mk["source"],
                    "source_url": mk.get("source_url"), "stale": "STALE" in (mk.get("notes") or ""), "notes": mk.get("notes") or ""} if mk else None}
    segs = []
    if prev:
        segs.append({"label": "Actual", "text": f"At the previous meeting ({long_date(prev['meeting'])}) the Committee chose {opt_text(change_key(prev['change']))}, "
                     f"{'leaving' if change_key(prev['change']) == 'hold' else 'setting'} the range at {rate_range(prev['target_range'])} ({prev['vote_for']}–{prev['vote_against']})."})
    if mk:
        pr = ", ".join(f"{v:g}% for {opt_text(k)}" for k, v in sorted(mk["probabilities"].items(), key=lambda x: -x[1]))
        segs.append({"label": "Market data", "text": f"Before the meeting, traders' bets in interest-rate [[futures|futures]] implied {pr} ({mk['source']}, as of {long_date(mk['as_of_date'])}"
                     + (", a few days before the simulation's [[cutoff|cutoff]]" if q["market"]["stale"] else "") + ")."})
    q["segments"] = segs
    return q


def headlines(m: dict, q: dict) -> dict:
    """D41: one plain-language takeaway per step, generated from the numbers."""
    c = sorted(m["counts"].items(), key=lambda x: -x[1])
    n = len(m["seats"])
    mk = q.get("market")
    h = {"question": (f"Would they raise, hold or cut from {q['range_text']}? Markets put {mk['probabilities'][mk['most_likely']]:g}% on {opt_text(mk['most_likely'])}."
                      if mk else f"Would they raise, hold or cut from {q['range_text']}?"),
         "inputs": f"The simulation could only read {m['total']} public items, all published before the cutoff dates.",
         "committee": f"{c[0][1]} of {n} simulated members preferred {opt_text(c[0][0])}" + (f"; {c[1][1]} preferred {opt_text(c[1][0])}." if len(c) > 1 else "."),
         "tally": (f"More than half of the simulated members wanted {opt_text(m['proposal'])}, so the Chair proposed it." if m["how"] == "absolute majority" else
                   f"The simulated members split {c[0][1]}\u2060–\u2060{c[1][1]}, so the Chair's own preference decided: {opt_text(m['proposal'])}." if "tie" in m["how"] else
                   f"No option had a majority, so the most popular one, {opt_text(m['proposal'])}, was proposed.")}
    v, A = m["vote"], m.get("actual_vote")
    if A:
        sim_d, real_d = set(v["dissenters"]), set(A["dissenters"])
        hit, wrong = sorted(sim_d & real_d), sorted(sim_d - real_d)
        h["vote"] = (f"Simulated {v['for']}\u2060–\u2060{v['against']}, real {A['for']}\u2060–\u2060{A['against']}: "
                     + (f"{len(hit)} of {len(real_d)} real dissenters named" + (f" ({', '.join(hit)})" if hit else "")
                        + (f", {len(wrong)} named wrongly ({', '.join(wrong)})" if wrong else "") + "." if real_d else
                        ("no one dissented, as simulated." if not sim_d else f"no one dissented, but the simulation named {', '.join(sorted(sim_d))}.")))
    else:
        h["vote"] = f"The simulated vote is {v['for']}\u2060–\u2060{v['against']}" + (f", with {', '.join(v['dissenters'])} voting no." if v["dissenters"] else ", with no dissents.")
    fed_n = len(m.get("fed_changed") or [])
    sim_n = m.get("sim_changed")
    add = lambda n: f" and added {n}" if n else ""  # noqa: E731
    prec = m.get("stmt_precision")
    both = round(prec * sim_n) if (prec is not None and sim_n) else None
    h["statement"] = (f"The simulated statement changed {sim_n} sentences{add(m.get('sim_added', 0))}"
                      + (f", {both} of them ones the Fed also changed" if both is not None else "")
                      + f"; the Fed changed {fed_n}{add(m.get('fed_added', 0))}." if A and sim_n is not None else
                      "The simulated statement edits the previous one for the simulated decision.")
    rows = {r["key"]: r for r in m["score_rows"]}
    if A and "decision" in rows:
        d = rows["decision"]
        mkt = next((b for b in d["baselines"] if b["name"] == "Market pricing"), None)
        part1 = ("Right on the decision" if d["right"] else "Wrong on the decision") + (", but so was the market" if d["right"] and mkt and mkt["right"] else "")
        vr = rows.get("votes")
        part2 = ""
        if vr:
            best = max(b["value"] for b in vr["baselines"])
            part2 = "; member votes " + ("beat" if vr["simulated"] > best else "tied" if vr["simulated"] == best else "trailed") + " the simplest baseline"
        h["score"] = part1 + part2 + "."
    else:
        h["score"] = f"Nothing is scored yet: on {short_date(m['meeting_end'])} each simulated answer is compared with reality and with these baselines."
    return h


def meeting_role(rec: dict, kind: str, variant: str) -> tuple:
    """D47: the picker label and one line saying what this meeting is (past re-run, early or official prediction)."""
    if kind == "backtest":
        return "past meeting, re-run", ("Past meeting, re-run afterwards as practice. Its inputs stop at the cutoffs, but the simulated "
                                        "members' profiles were written later, so it is not a clean test.")
    meetings = snap.load_meetings()
    fin = next((m for n, m in meetings.items() if m["meeting_end"] == rec["meeting_end"] and n.endswith("-final")), None)
    if variant == "early":
        made = short_date(rec["runs"][0]["assembled_at"][:10])
        when = ""
        if fin:
            c = snap.compute_cutoffs(fin)
            last = (c.data - __import__("datetime").timedelta(days=1)).date().isoformat()
            when = f" on {date_span(last, fin['meeting_start'])}"
        return "early prediction", (f"Early prediction, made {made}, before the meeting. The official prediction comes from the final runs{when}, "
                                    "with the latest data; this early one is shown for progress and isn't graded.")
    return "official prediction", "Official prediction from the final runs, committed before the decision and graded against the standards."


def explainer(backtests: List[dict], headline: dict) -> dict:
    metas = []
    def full(rec, kind, variant):
        m = {"id": rec["snapshot"], "meeting_end": rec["meeting_end"], "kind": kind, "variant": variant, "mock": rec.get("mock", False),
             **explainer_meeting(rec)}
        sc_ = rec["scores"].get(rec["runs"][0]["run"]) or {}
        st = sc_.get("statement") if not sc_.get("error") else None
        m["fed_changed"] = (st or {}).get("fed_changed")
        m["sim_changed"] = len(st["sim_changed"]) if st and "sim_changed" in st else None
        m["stmt_precision"] = (st or {}).get("changed_precision")
        S_ = rec["statement"]
        m["sim_added"] = sum(1 for e in sentence_edits(S_["previous"], S_["simulated"], 99) if not e["from"])
        m["fed_added"] = sum(1 for e in sentence_edits(S_["previous"], S_["actual"], 99) if not e["from"]) if S_.get("actual") else 0
        m["label"], m["role_line"] = meeting_role(rec, kind, variant)
        m["how_plain"] = how_plain(m.get("how") or "")
        ros = snap.SNAPSHOTS_DIR / rec["snapshot"] / "items" / "fed_records" / "roster.json"
        ro = json.loads(ros.read_text()) if ros.exists() else {}
        m["chair_line"] = (f"{ro['chair']} chairs the committee" + (f" and {ro['vice_chair']} is Vice Chair" if ro.get("vice_chair") else "")
                           + ". Simulated members sometimes mention roles they held earlier.") if ro.get("chair") else ""
        m["run_note"] = (f"Showing run 1 of {len(rec['runs'])}; the prediction combines every member's preference across all {len(rec['runs'])} runs."
                         if len(rec["runs"]) > 1 else "")
        m["question"] = question_block(rec)
        m["headlines"] = headlines(m, m["question"])
        m["segments"]["question"] = m["question"]["segments"]
        return m
    for rec in sorted(backtests, key=lambda b: b["meeting_end"]):
        metas.append(full(rec, "backtest", ""))
    for v, rec in sorted((headline.get("runs_by_variant") or {}).items()):
        metas.append(full(rec, "headline", rec.get("variant") or v))
    # D41: open on the meeting with real dissents; the headline (official final runs first) becomes the default once it has an actual result.
    decided = sorted((m for m in metas if m["kind"] == "headline" and m.get("actual_vote")), key=lambda m: m["variant"] != "final")
    default = (decided[0]["id"] if decided else None) or (
        max(metas, key=lambda m: (len((m.get("actual_vote") or {}).get("dissenters", [])), m["meeting_end"]))["id"] if metas else None)
    return {"meetings": metas, "default": default,
            "steps": [{"key": "inputs", "name": "The inputs"}, {"key": "committee", "name": "The committee"}, {"key": "tally", "name": "The Chair's tally"},
                      {"key": "vote", "name": "The vote"}, {"key": "statement", "name": "The statement"}, {"key": "score", "name": "The scorecard"}]}


# ---- D46 (#22): the whole project on the page (display only; every status is computed from the repo)

TOKEN_LIMIT = 1_300_000  # E7 (SPEC §6a)
PARITY = 90.0            # E3: a right call is parity, not an edge, when the market had this much on it

DECISIONS = [
    ("Replaced the Chair rule after it failed October, and kept December as the clean test",
     "The first rule proposed whatever the fewest members would vote against; it proposed a hike in October when the "
     "committee held. The new rule takes whatever more than half of the members prefer. Because it was chosen after "
     "seeing October, October no longer counts as a clean test of it; December does."),
    ("Rebuilt the evidence summaries when the cheap version dropped the decisive sentences",
     "Both September runs expected a hold because the shortened evidence lost members' strongest policy sentences. "
     "The fix puts each member's clearest statements of where they stand first."),
    ("Refused to refit members to October's surprises",
     "In speeches, the real Logan called for more rate rises but didn't dissent in October; the real Cook said little and "
     "did dissent. The simulation got both backwards. Rewriting their profiles after seeing October would void the test, "
     "so both stay as written and the miss is a stated limit."),
    ("Fixed in advance how repeat runs become one prediction",
     "Before any December data, the rule for combining repeated runs (count every member's preference across all runs) "
     "and for breaking a tie (by market pricing) was written down, so the official prediction can't be picked after "
     "seeing which run looks best."),
    ("Spent the usage budget on real runs, not a rehearsal",
     "The September and October runs already exercised the whole pipeline, so the rehearsal's committee stage was "
     "skipped and recorded as skipped, leaving the budget for December."),
]

TESTING_CAUGHT = [
    ("A missing government report inflated inflation", "A 2025 shutdown meant one month of consumer prices was never published, "
     "and the code counted 12 months back by position, so August 2026 inflation showed 3.71% instead of 3.35%. A simulated "
     "member's reasoning exposed it; values are now matched by calendar date and a check fails on the old numbers."),
    ("Short evidence hid the decisive sentences", "Cutting each member's reading to save cost dropped their conclusions, so "
     "both September test runs expected a hold. The evidence now puts each member's clearest statements first and includes "
     "what markets expected."),
    ("The first Chair rule failed a real meeting", "It proposed a rise in October when the committee held, so it was replaced, "
     "and October no longer counts as a clean test of the new rule."),
    ("The reasoning grader's first attempt was unfair", "The packets it graded left out lines the members had actually quoted, "
     "so some reasoning looked unsupported when it wasn't. The packet builder was fixed, every member re-graded, and both "
     "attempts kept."),
    ("The grader's planted test was too easy to half-pass", "The reasoning grader must catch planted mismatches (one member's "
     "claim paired with another's evidence) before its grades count. On the final runs it missed the same planted case twice, "
     "because the planted case kept shared evidence (the minutes, inflation data) that half-supported the claim. Now a planted "
     "case keeps only the other member's own speeches; all three runs were re-graded and caught 4 of 4. This change came after "
     "the failure and makes passing easier; both earlier attempts are kept."),
    ("A simulated member leaned on its profile, not its cited sources", "The owner's reads of the final runs found the simulated "
     "Warsh, in two separate runs, building his case on a test of inflation 'clearly and at sufficient speed' that none of his "
     "cited speeches contain, once in quotation marks. The model grader noticed it too but counted it as a partial stretch, so "
     "the reasoning standard is not met for two of the three final runs. The cause, found later: the test is real Warsh wording "
     "quoted in his profile, but missing from the evidence he could cite. A new rule (cite a line that says it, or say it comes "
     "from the profile) and a check script were retested after the fact on the same inputs: profile wording presented as cited "
     "went from 2 or 3 per run to none in three calls, and the owner's reads marked all three retests as grounded. December's result stands."),
    ("A score display error found by hand", "Recomputing the copy-the-last-statement score by hand found a display error "
     "in a worksheet; a test now guards it."),
]

LIMITS_SHORT = ("Only two past meetings, with two real dissents, so the sample is small. The members' profiles were written after "
                "those meetings. Market odds come from news reports, and some are several days old. Agents are kept apart only "
                "by their instructions. In two of three final runs a simulated member's reasoning went beyond its sources. Only the "
                "2026 voters have profiles: the January 2027 voters need new ones first. December is the one clean test.")

CREDITS = [
    ("Sources", "Federal Reserve Board and Reserve Bank statements, minutes, projections and speeches; FRED and ALFRED "
                "economic data (Federal Reserve Bank of St. Louis; uses the FRED API but is not endorsed by it); CME "
                "FedWatch probabilities as reported in news articles (247 Wall St, Norada Real Estate, StockTwits via Yahoo "
                "Finance, CoinGabbar), each linked in the repository. Fonts: IBM Plex Mono and Public Sans (SIL Open Font "
                "License). PDF text extraction uses Apple's PDFKit."),
    ("AI use", "Built with Claude Code (Claude Opus) under a course seat: the agent drafted and implemented each issue, "
               "wrote the collection scripts, checks, scorer and this page, and ran the committee (one AI call per "
               "member, each reading only its own packet). A different model (Claude Sonnet) grades the members' "
               "reasoning. The owner approved every issue, decision, snapshot freeze and committee run, marked the "
               "sampled members' reasoning by hand, and corrected or rejected the agent where the evidence said so. At the "
               "owner's request the agent writes the December verdict, labeled as agent-written."),
    ("Validation", "The agent's work counts only where a test or a scored result shows it: automated tests, a "
                   "verification report for every snapshot, hand checks, and every run scored against simple baselines."),
]


def results_lock_count() -> int:
    f = ROOT / "tests" / "results-lock.json"
    return len(json.loads(f.read_text()).get("files", {})) if f.exists() else 0


REPO_URL = "https://github.com/vanderbilt-ai-studies/shadow-fomc"


def use_it() -> List[tuple]:
    """How to run it yourself and keep it going for future meetings (from the calendar file and the repo)."""
    import next_meeting as nm
    try:
        m = nm.upcoming()
    except (OSError, ValueError, KeyError):
        m = None
    nxt = (f"The next meeting is {long_date(m['start'])} to {long_date(m['end'])} (dates tentative on the Fed's calendar). "
           f"'next_meeting.py next' prints its key dates; 'next_meeting.py status {m['end']}' gives the checklist."
           if m else "Add the next year's meeting dates to data/fomc-calendar.json from the Fed's calendar.")
    return [
        ("The code is public", f"Everything is at {REPO_URL}: the code, the specification, every run and score, and the "
         "issues that directed the work. Python's standard library only; a Mac is needed for one step."),
        ("Run it for the next meeting", "Open the folder in Claude Code and say \"run the next meeting\": a guided skill checks your "
         "setup, finds the next meeting, works through a 14-step checklist and stops to ask before anything costly or "
         "permanent (freezing the inputs, each committee run, publishing). By hand: 'python3 scripts/next_meeting.py setup', "
         "then 'next', then 'status'. " + nxt),
        ("New voters", "Each January four Reserve Bank voting seats rotate, and members join or leave. A new member needs a "
         "profile written from their public record, checked against the first meeting it is used in, before its skill is "
         "built (docs/NEW-MEMBER.md). The January 2027 voters' profiles don't exist yet, and correcting a January roster still "
         "needs an approved method; the checklist flags both."),
        ("Built to keep running", "Each meeting adds its own snapshot and results and never changes earlier ones. The Fed "
         "calendar is a data file, the source check runs before each blackout, and past outputs are fingerprinted."),
    ]


def snap_name(n: str) -> str:
    m = snap.load_meetings()[n]
    v = n[len(m["meeting_end"]) + 1:] if n != m["meeting_end"] else ""
    return short_date(m["meeting_end"]).rsplit(",", 1)[0] + (f" {v}" if v else "")


def frozen_hash(snapshot: str) -> Optional[str]:
    f = snap.SNAPSHOTS_DIR / snapshot / snap.FROZEN
    return json.loads(f.read_text())["sha256"] if f.exists() else None


def git_out(*args) -> str:
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""


def run_commit(run_dir: Path) -> Optional[dict]:
    """The commit that added this run, and whether a remote branch has it (pushed)."""
    line = git_out("log", "--diff-filter=A", "--format=%h|%cI", "-1", "--", str((run_dir / "run.json").relative_to(ROOT)))
    if not line:
        return None
    h, when = line.split("|")
    return {"commit": h, "at": when, "pushed": bool(git_out("branch", "-r", "--contains", h))}


def latest_grades(run_dir: Path) -> Optional[dict]:
    a = gr.attempts(run_dir)
    f = a[-1] / "grades.json" if a else None
    return json.loads(f.read_text()) if f and f.exists() else None


def owner_sheet_rows(path: Path, pattern: str) -> tuple:
    """(filled, total) rows of an owner sheet: a row counts as filled when its owner column isn't blank."""
    if not path.exists():
        return 0, 0
    rows = [r for r in path.read_text().splitlines() if re.match(pattern, r)]
    filled = [r for r in rows if [c.strip() for c in r.strip("|").split("|")][2:3] != [""]]
    return len(filled), len(rows)


def tie_reading(model: float, baseline: float, higher_is_better: bool = True) -> str:
    """D51 (#27): a pass that rests only on equality with a baseline is parity, not added value."""
    if model == baseline:
        return "parity with the baseline, not added value"
    better = model > baseline if higher_is_better else model < baseline
    return "better than the baseline" if better else "worse than the baseline"


def owner_marks(path: Path, snapshot: str) -> Dict[str, List[tuple]]:
    """The owner's E8 marks for one snapshot's runs: {run: [(member, mark), ...]} from the calibration sheet."""
    out: Dict[str, List[tuple]] = {}
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].startswith(f"results/{snapshot}/run-") and cells[2]:
            out.setdefault(cells[0].rsplit("/", 1)[1], []).append((cells[1], cells[2].lower()))
    return out


def grader_tokens(meeting_dir: Path) -> Optional[int]:
    """All reasoning-grader tokens for a meeting, every attempt counted."""
    f = meeting_dir / "reasoning-grades" / "tokens.json"
    if not f.exists():
        return None
    return sum(a.get("total", 0) for a in json.loads(f.read_text()).get("attempts", {}).values()) or None


def peer_trial_results(path: Optional[Path] = None) -> List[dict]:
    """Every recorded peer trial (E9): its pass cell and time used. A trial passes only if its pass cell starts with "Yes"."""
    f = path or ROOT / "tests" / "peer-trial.md"
    if not f.exists():
        return []
    out = []
    for block in re.split(r"^## ", f.read_text(), flags=re.M):
        if block.startswith("Practice run"):
            continue  # simulated reader, doesn't count for E9
        m = re.search(r"^\| Pass \(all three right within 5 minutes\)\? \|\s*([^|]*)\|", block, re.M)
        if m and m.group(1).strip():
            t = re.search(r"^\| Time used \|\s*([^|]*)\|", block, re.M)
            out.append({"passed": m.group(1).strip().lower().startswith("yes"), "pass_cell": m.group(1).strip(),
                        "time": t.group(1).strip() if t else ""})
    return out


def e9_row(trials: List[dict]) -> tuple:
    """E9 state and status from the recorded trials; every trial is reported, a pass in any one meets it."""
    if not trials:
        return "pending", "Pending: run with the December result on the page."
    text = " ".join(f"Trial {i}: {'passed' if t['passed'] else 'not passed'} ({t['pass_cell'].split(': ', 1)[-1]})."
                    for i, t in enumerate(trials, 1))
    return ("met" if any(t["passed"] for t in trials) else "notmet"), text


def peer_trial_done() -> bool:
    return bool(peer_trial_results())


def date_span(a: str, b: str) -> str:
    """'Dec 7–8, 2026' for two days in the same month, else both dates."""
    da, db = datetime.fromisoformat(a[:10]), datetime.fromisoformat(b[:10])
    if (da.year, da.month) == (db.year, db.month):
        return f"{da.strftime('%b')} {da.day}–{db.day}, {db.year}"
    return f"{short_date(a)} to {short_date(b)}"


def pct(x: float) -> str:
    return f"{x:g}%"


def move_size(k) -> float:
    """Percentage points moved by a decision key (raise_25 -> 0.25, lower_50 -> -0.5, hold -> 0)."""
    if not k or k == "hold":
        return 0.0
    return (1 if k.startswith("raise") else -1) * int(k.split("_")[1]) / 100


def opening_answers(day, prediction, kind_note, ps, pred_key, market_top, past_text, actual_rng=None) -> list:
    """Opening screen: the three things a newcomer should be able to say after five minutes (E9),
    generated from the results. ps is the pooled score once the decision is known, else None."""
    q1 = (prediction + (" " + kind_note if kind_note else "")).strip()
    if ps is None:
        q2 = (f"Not announced yet. The Fed announces on {long_date(day)} at 2 p.m. ET; this page is updated afterwards."
              if day else "Not announced yet.")
        parity = (f" With {pct(market_top[1])} of market odds already on {opt_text(market_top[0])}, a right rate call would only match the market."
                  if market_top and market_top[0] == pred_key and market_top[1] >= PARITY else "")
        q3 = "For December, scored after the decision." + parity + (" At the two past meetings, re-run as practice: " + past_text if past_text else "")
    else:
        act = ps["actual_decision"]
        dis = ps.get("actual_dissenters") or []
        q2 = (opt_text(act).capitalize() + (f", to {rate_range(actual_rng)}" if actual_rng else "")
              + f"; vote {ps['actual_vote'].replace('-', '–')}"
              + (f", with {len(dis)} dissent{'s' if len(dis) != 1 else ''}." if dis else ", no dissents."))
        m = bool(ps["decision_right"])
        def cmp(name, b):
            if b is None:
                return f"no {name} was recorded"
            if m and not b:
                return f"beat {name} (it was wrong)"
            if m and b:
                return f"matched {name} (both right)"
            if not m and b:
                return f"lost to {name} (it was right)"
            return f"did no better than {name} (both wrong)"
        mb = ps.get("market_baseline")
        q3 = (f"On the rate, the prediction was {'right' if m else 'wrong'}: it {cmp('the market', mb['right'] if mb else None)} "
              f"and {cmp('“no change”', act == 'hold')}. Dissents and the statement are scored in “How it scored”.")
    return [{"q": "What does it predict for December?", "a": q1},
            {"q": "What did the Fed decide?", "a": q2},
            {"q": "Did it beat the simple guesses?", "a": q3}]


def of12(text) -> int:
    """'12 of 12' -> 12."""
    return int(str(text).split(" of ")[0]) if text else 0


def plain_baseline_record(results_dir: Path, snapshot: str) -> Optional[dict]:
    """D50 (#26): the plain-model baseline's score and cost for a snapshot, if it was run and scored."""
    d = results_dir / snapshot / "plain-baseline"
    sc_, run = load_json(d / "score.json"), load_json(d / "run.json")
    if not sc_ or not run or run.get("check") != "pass":
        return None
    return {"score": sc_, "tokens": run.get("tokens")}


def quote_start(sentence: str, words: int = 8) -> str:
    w = sentence.split()
    return " ".join(w[:words]) + ("…" if len(w) > words else "")


def scored_e4_e6(fin: dict, ps: dict, plain: Optional[dict]) -> dict:
    """E4–E6 (SPEC §6a) for the official final prediction once the decision is known, with D51 tie readings
    and the D50 plain-model comparison. Standards as written; only the reading of ties is added."""
    S = [v for _, v in sorted((fin.get("scores") or {}).items())]
    if not S:
        return {}
    mean = lambda xs: sum(xs) / len(xs)
    out = {}
    # E4: dissents (official pooled prediction), member votes and dissent Brier (mean over final runs)
    actual = ps.get("actual_dissenters") or []
    predicted = (ps.get("dissenters_right") or []) + (ps.get("false_dissenters") or [])
    if actual:
        rec = len(ps.get("dissenters_right") or []) / len(actual)
        d_ok = rec >= 0.5 and len(ps.get("false_dissenters") or []) <= 1
        d_txt = (f"Dissenters: {len(ps.get('dissenters_right') or [])} of {len(actual)} named"
                 + (f", {len(ps['false_dissenters'])} false" if ps.get("false_dissenters") else "") + ".")
    else:
        d_ok = len(predicted) <= 1
        d_txt = ("None predicted, none occurred." if not predicted else f"{len(predicted)} predicted, none occurred.")
    vm = mean([of12(x["votes"]["members_right_on_actual_proposal"]) for x in S])
    vb = max(of12(S[0]["votes"]["baseline1_right"]), of12(S[0]["votes"]["baseline2_right"]))
    bm = round(mean([x["votes"]["model_brier"] for x in S]), 3)
    bb = min(S[0]["votes"]["baseline1_brier"], S[0]["votes"]["baseline2_brier"])
    e4_ok = d_ok and vm >= vb and bm < bb
    e4 = (f"{d_txt} Members' votes right: {vm:g} of 12 vs the best simple guess's {vb} of 12, {tie_reading(vm, vb)}. "
          f"Dissent odds score (Brier, lower is better; mean over final runs): {bm:g} vs the best simple guess's {bb:g}, "
          f"{tie_reading(bm, bb, higher_is_better=False)}.")
    if not actual:
        e4 += " With nobody dissenting, low odds for everyone score almost perfectly, so this is weak evidence."
    out["E4"] = ("met" if e4_ok else "notmet", e4)
    # E5: every final run's statement against the standard
    st0 = S[0]["statement"]
    e5_ok = all(x["statement"]["changed_precision"] >= 0.67 and x["statement"]["changed_recall"] >= 0.5
                and x["statement"]["beats_copy_last"] for x in S)
    rng = lambda k: "–".join(sorted({f"{x['statement'][k]:g}" for x in S}))
    e5 = (f"Changed sentences: precision {rng('changed_precision')}, recall {rng('changed_recall')}; "
          f"word similarity {rng('word_similarity')} vs copying the last statement {st0['copy_last_baseline_similarity']:g}.")
    prev = stmt.sentences(stmt.previous_statement(fin["snapshot"])[1])
    missed = sorted(set(st0["fed_changed"]) - set().union(*[set(x["statement"]["sim_changed"]) for x in S]))
    if missed:
        e5 += " Missed the Fed's change to: " + "; ".join("“" + quote_start(prev[i]) + "”" for i in missed if i < len(prev)) + "."
    out["E5"] = ("met" if e5_ok else "notmet", e5)
    # E6: dots, mean absolute error over this year, the next two and the longer run
    y = int(fin["meeting_end"][:4])
    hs = [str(y), str(y + 1), str(y + 2), "Longer run"]
    dots = [x["dots"] for x in S if x.get("dots") and x["dots"].get("abs_error")]
    if dots and fin.get("sep"):
        me = round(mean([mean([d["abs_error"][h] for h in hs]) for d in dots]), 3)
        be = round(mean([dots[0]["baseline_abs_error"][h] for h in hs]), 3)
        cur = max(d["abs_error"][str(y)] for d in dots)
        e6_ok = me <= be and cur <= 0.25
        out["E6"] = ("met" if e6_ok else "notmet",
                     f"Average miss on the middle dot ({', '.join(hs)}): {me:g} point vs {be:g} for repeating the last projections, "
                     f"{tie_reading(me, be, higher_is_better=False)}; this year's off by {cur:g}. (The test uses these four; the walkthrough's dot row also counts "
                     f"{', '.join(h for h in dots[0]['abs_error'] if h not in hs) or 'no other year'}, so its numbers differ.) Partial: 12 voters against "
                     f"{dots[0].get('note', 'all participants').split(' of ')[-1].split(' who')[0]}.")
    # D50: the plain model on the same E3–E5 standards
    if plain:
        P_ = plain["score"]
        pv, pst = P_["votes"], P_["statement"]
        p_e3 = bool(P_["decision"]["right"])
        p_e4 = (len(pv.get("predicted_dissenters") or []) <= 1 if not actual else True) and of12(pv["members_right_on_actual_proposal"]) >= vb and pv["brier"] < bb
        p_e5 = pst["changed_precision"] >= 0.67 and pst["changed_recall"] >= 0.5 and pst["beats_copy_last"]
        better, worse = [], []
        for name, cm, pm, hib in (("dissent odds score", bm, pv["brier"], False),
                                  ("statement precision", mean([x["statement"]["changed_precision"] for x in S]), pst["changed_precision"], True),
                                  ("statement recall", mean([x["statement"]["changed_recall"] for x in S]), pst["changed_recall"], True),
                                  ("statement similarity", mean([x["statement"]["word_similarity"] for x in S]), pst["word_similarity"], True)):
            r = tie_reading(cm, pm, hib)
            (better if r.startswith("better") else worse if r.startswith("worse") else []).append(f"{name} ({cm:g} vs {pm:g})")
        run_tokens = [r["tokens"] if isinstance(r.get("tokens"), int) else (r.get("tokens") or {}).get("total") for r in fin["runs"]]
        out["plain"] = {"passes": {"E3": p_e3, "E4": p_e4, "E5": p_e5}, "better": better, "worse": worse,
                        "tokens": plain["tokens"], "run_tokens": round(mean([t for t in run_tokens if t])),
                        "text": (f"The same AI model in one plain call, with the same inputs and no simulated committee: "
                                 f"{opt_text(P_['decision']['plain_model'])} ({'right' if p_e3 else 'wrong'}), vote {pv['predicted'].replace('-', '–')}, "
                                 f"members' votes {pv['members_right_on_actual_proposal']}, dissent odds score {pv['brier']:g}; statement precision "
                                 f"{pst['changed_precision']:g}, recall {pst['changed_recall']:g}, similarity {pst['word_similarity']:g}. "
                                 f"It {'passes' if p_e3 and p_e4 and p_e5 else 'does not pass'} the same rate, votes and statement tests"
                                 f"{'' if p_e3 and p_e4 and p_e5 else ' (' + ', '.join(k for k, v in (('rate', p_e3), ('votes', p_e4), ('statement', p_e5)) if not v) + ' not met)'}. "
                                 f"The committee did better on " + (", ".join(better) or "nothing") + "; worse on " + (", ".join(worse) or "nothing")
                                 + f". Cost: {plain['tokens']:,} tokens vs about {round(mean([t for t in run_tokens if t])):,} for one committee run.")}
    out["vote_tie"] = vm == vb
    out["no_dissents"] = not actual
    return out


def verdict_block(E: List[dict], extra: dict) -> Optional[dict]:
    """The weighing rule (SPEC §6a) applied to the computed rows, with D50/D51 qualifiers. Labeled agent-written (D48)."""
    st_ = {r["id"]: r["state"] for r in E}
    if any(st_.get(k) == "pending" for k in ("E3", "E4", "E5")):
        return None
    if not (st_.get("E1") == "met" and st_.get("E2") == "met"):
        rule = "Not a clean prediction: a gate (no hindsight, or published before the decision) failed."
    elif st_.get("E3") == "met" and (st_.get("E4") == "met" or st_.get("E5") == "met"):
        rule = "By the rule written before December: adds value over the simple guesses (rate right, and votes or statement beat their baselines)."
    elif st_.get("E3") == "met":
        rule = "By the rule written before December: matches the market, no added value shown."
    else:
        rule = "By the rule written before December: the rate call was wrong."
    q = []
    if extra.get("vote_tie"):
        q.append("the members' votes only tie the simple guess (parity, not added value)")
    if extra.get("no_dissents"):
        q.append("nobody dissented, so the part the project exists for, calling dissents, wasn't tested")
    pl = extra.get("plain")
    if pl and all(pl["passes"].values()):
        q.append(f"one plain call to the same AI model passes the same rate, votes and statement tests at about "
                 f"1/{max(1, round(pl['run_tokens'] / pl['tokens']))} the cost of one committee run, so the simulated committee hasn't shown it adds value over that")
    text = rule + (" But " + "; ".join(q) + "." if q else "")
    return {"label": "Verdict, written by the AI agent at the owner's request; full reasoning in the write-up",
            "text": text, "link": REPO_URL + "/blob/main/docs/WRITEUP.md#december-9-2026"}


def project(out: dict, results_dir: Path) -> dict:
    meetings = snap.load_meetings()
    h = out["headline"]
    day = h.get("meeting_end")
    info = h.get("variant_info") or {}
    runs = h.get("runs_by_variant") or {}
    early, final = runs.get("early"), runs.get("final")
    official = final or early
    P = (official or {}).get("pooled") or {}
    ps = P.get("score") or {}
    scored = bool(ps.get("available"))
    market = (official or {}).get("market")
    pred_key = P.get("decision")
    first = (official or {}).get("runs", [{}])[0] if official else {}

    # December: the live test
    dec = {"title": "December: the live test", "meeting_end": day}
    if official:
        rng = (first.get("decision") or {}).get("target_range")
        votes = sorted({f"{r['vote']['for']}–{r['vote']['against']}" for r in official["runs"]})
        dissenters = sorted({d["name"] for r in official["runs"] for d in r.get("dissents", [])})
        others = {k: v for k, v in (P.get("pooled_counts") or {}).items() if v and k != pred_key}
        who = {k: sorted(surname(n) for n, prefs in (P.get("preferences_by_member") or {}).items() if k in prefs) for k in others}
        which = "final" if final else "early"
        dec["prediction"] = (f"{opt_text(pred_key).capitalize()}" + (f", to {rate_range(rng)}" if rng else "") + f"; vote {' or '.join(votes)}"
                             + (f", with {names(dissenters, True)} dissenting." if dissenters else ", no dissents."))
        dec["basis"] = (f"Pooled across {P.get('runs')} {which} runs: {P.get('pooled_counts', {}).get(pred_key, 0)} of "
                        f"{P.get('preferences_pooled')} simulated member preferences"
                        + "".join(f"; {v} for {opt_text(k)} ({names(who[k], True)})" for k, v in others.items()) + ".")
        ep = results_dir / early["snapshot"] / "pooled-d35.json" if (final and early) else None
        compare = ""
        if ep and ep.exists():
            E_ = json.loads(ep.read_text())
            eo = {k: v for k, v in (E_.get("pooled_counts") or {}).items() if v and k != pred_key}
            ew = {k: sorted(surname(n) for n, prefs in (E_.get("preferences_by_member") or {}).items() if k in prefs) for k in eo}
            compare = (f" The early runs (Nov 29, same speeches, economic data released before Nov 28) had {E_.get('pooled_counts', {}).get(pred_key, 0)} of "
                       f"{E_.get('preferences_pooled')} for {opt_text(pred_key)}" + "".join(f" and {v} for {opt_text(k)} ({names(ew[k], True)})" for k, v in eo.items())
                       + "; the only input change was the data released Nov 28 to Dec 7.")
        dec["official"] = ("This is the official prediction (final runs)." + compare if final else
                           "Early runs only: the official prediction comes from the final runs, just before the meeting, "
                           "with the latest data.")
    else:
        dec["prediction"], dec["basis"], dec["official"] = "Not made yet.", "", ""
    if market:
        top = market["probabilities"].get(pred_key) if pred_key else None
        dec["market"] = (f"Market odds as of {short_date(market['as_of_date'])}: "
                         + ", ".join(f"{pct(v)} on {opt_text(k)}" for k, v in sorted(market["probabilities"].items(), key=lambda x: -x[1]))
                         + f". Source: {market['source']}" + ("; a news-report reading, not an exact daily figure." if (market.get("notes") or "").startswith("STALE") else "."))
        dec["parity"] = (f"With {pct(top)} already on the same outcome, a right rate call would match the market, not beat it; "
                         "the test is in what markets don't price: who dissents, how the statement changes, where the dots land."
                         if top is not None and top >= PARITY else "")
    fin = info.get("final") or {}
    tl = []
    if early:
        tl.append({"when": short_date(early["runs"][0]["assembled_at"][:10]), "what": f"Early snapshot frozen; {len(early['runs'])} early runs committed", "done": True})
    else:
        tl.append({"when": "Before the blackout", "what": "Early snapshot frozen; early runs committed", "done": False})
    if fin:
        tl.append({"when": date_span(fin["last_data_day"], fin["meeting_start"]),
                   "what": f"Final snapshot frozen with the last data; final runs; official prediction pushed before 2 p.m. ET on {short_date(day)}",
                   "done": bool(final)})
    tl.append({"when": f"{short_date(day)}, 2 p.m. ET" if day else "Decision day", "what": "The Fed announces; every run is scored against reality and the baselines", "done": scored})
    tl.append({"when": "After the decision", "what": "Page updated with the result; verdict against the standards below", "done": scored and peer_trial_done()})
    dec["timeline"] = tl

    # How it's judged (E1–E9, SPEC §6a); the standards apply to the official final prediction
    def st(variant_rec, fn):
        return fn(variant_rec) if variant_rec else None
    E = []
    def row(i, name, standard, state, status):
        E.append({"id": i, "name": name, "standard": standard, "state": state, "status": status})

    def hash_ok(rec):
        sha = frozen_hash(rec["snapshot"])
        return bool(sha) and all(r.get("snapshot_hash") == sha for r in rec["runs"])
    e1 = [(v, st(runs.get(v), hash_ok)) for v in ("early", "final")]
    row("E1", "No hindsight in the inputs", "Both December snapshots frozen; every run read the frozen copy", 
        "notmet" if any(ok is False for _, ok in e1) else ("met" if all(ok for _, ok in e1) else "ontrack" if any(ok for _, ok in e1) else "pending"),
        " ".join(f"{v.capitalize()}: " + ("met. The inputs were frozen and every run read exactly the frozen copy (its fingerprint matches)." if ok else
                                         "not met." if ok is False else "pending.") for v, ok in e1))

    def pushed_runs(rec):
        cs = [run_commit(results_dir / rec["snapshot"] / r["run"]) for r in rec["runs"]]
        return cs
    def e2_text(v):
        rec = runs.get(v)
        if not rec:
            return f"{v.capitalize()}: pending.", None
        cs = pushed_runs(rec)
        ok = all(c and c["pushed"] and c["at"][:10] < day for c in cs) if day else False
        return (f"{v.capitalize()}: {len(cs)} runs saved to the public project history on {short_date(max(c['at'] for c in cs)[:10])}, before the decision." if ok
                else f"{v.capitalize()}: not all runs pushed yet."), ok
    e2 = [e2_text(v) for v in ("early", "final")]
    row("E2", "Published before the decision", "Every December run and the official prediction pushed before 2 p.m. ET on decision day",
        "met" if all(ok for _, ok in e2) else ("ontrack" if any(ok for _, ok in e2) else "pending"), " ".join(t for t, _ in e2))

    if scored:
        right = ps["decision_right"]
        row("E3", "Rate decision right", "The official prediction names the actual target range", "met" if right else "notmet",
            ("Right" if right else "Wrong") + f": predicted {opt_text(pred_key)}, actual {opt_text(ps.get('actual_decision'))}." + (" Parity with the market, not an edge." if dec.get("parity") and right else ""))
    else:
        row("E3", "Rate decision right", "The official prediction names the actual target range (parity, not an edge, if the market had 90%+ on it)",
            "pending", f"Scored after the decision. {'Official prediction' if final else 'Early prediction'}: {opt_text(pred_key) if pred_key else 'none yet'}." + (" " + dec["parity"].split(";")[0] + "." if dec.get("parity") else ""))
    extra = scored_e4_e6(final, ps, plain_baseline_record(results_dir, final["snapshot"])) if (scored and final) else {}
    e4s = extra.get("E4") or ("pending", "Scored after the decision. " + (f"{'Official prediction' if final else 'Early runs'}: {dec['prediction'].split('; ', 1)[-1]}" if official else ""))
    row("E4", "Dissents and votes right", "Named dissenters match (recall 0.5+, at most 1 false); votes and dissent odds beat the simple baselines", *e4s)
    e5s = extra.get("E5") or ("pending", "Scored after the decision against the Fed's actual statement.")
    row("E5", "Statement edits right", "Changed sentences match the Fed's (precision 0.67+, recall 0.5+) and closer than copying the last statement", *e5s)
    e6s = extra.get("E6") or ("pending", "Scored after the decision (December has new projections); a partial comparison, since only the 12 voters are simulated.")
    row("E6", "Dots close", "Closer than repeating the last projections, and this year's middle forecast within 0.25 point", *e6s)

    def tokens_of(rec):
        return [r["tokens"] if isinstance(r.get("tokens"), int) else (r.get("tokens") or {}).get("total") for r in rec["runs"]]
    e7 = []
    for v in ("early", "final"):
        rec = runs.get(v)
        if rec:
            ts = [t for t in tokens_of(rec) if t]
            gt = grader_tokens(results_dir / rec["snapshot"])
            e7.append((f"{v.capitalize()}: " + ", ".join(f"{t:,}" for t in ts) + f" tokens per run, the units of text the AI reads and writes (limit {TOKEN_LIMIT:,})"
                       + (f"; grading their reasoning took {gt:,} more, all attempts counted." if gt else "."),
                       all(t <= TOKEN_LIMIT for t in ts) and bool(ts)))
        else:
            e7.append((f"{v.capitalize()}: pending (at least 2 runs, 3 planned).", None))
    row("E7", "Cost and timing", f"Each committee run at most {TOKEN_LIMIT:,} tokens; at least 2 final runs done before the meeting",
        "notmet" if any(ok is False for _, ok in e7) else ("met" if all(ok for _, ok in e7) else "ontrack"), " ".join(t for t, _ in e7))

    cites = (official or {}).get("citations") or []
    unresolved = (official or {}).get("unresolved_citations") or []
    graded = []
    for v in ("early", "final"):
        rec = runs.get(v)
        for r in (rec or {}).get("runs", []):
            g = latest_grades(results_dir / rec["snapshot"] / r["run"])
            if g:
                dc = sum(b["decoys_caught"] for b in g["batches"]); dn = sum(b["decoys"] for b in g["batches"])
                part = sum(g["counts"][k]["partly"] for k in g["counts"])
                tot = sum(sum(g["counts"][k].values()) for k in g["counts"])
                graded.append(f"{v} {r['run'].replace('-', ' ')}: {g['members_consistent']} of {g['members_total']} members' views follow from their sources, "
                              f"though {part} of {tot} stated reasons go partly beyond the lines cited (it caught {dc} of {dn} planted mismatches)")
    sheet = ROOT / "tests" / "reasoning-grader-calibration.md"
    marked, total = owner_sheet_rows(sheet, r"^\| results/")
    person, person_state = [], None
    if final:
        marks = owner_marks(sheet, final["snapshot"])
        per = []
        for r in final["runs"]:
            ms = marks.get(r["run"], [])
            if len(ms) < 3:
                per = None
                break
            yes = sum(1 for _, mk_ in ms if mk_.startswith("yes"))
            misses = [m for m, mk_ in ms if not mk_.startswith("yes")]
            per.append((r["run"], yes, len(ms), misses))
        if per:
            person_state = "met" if all(y == n for _, y, n, _ in per) else "notmet"
            person.append("Owner's check (3 random members per final run, all must hold up): " + "; ".join(
                f"{run.replace('-', ' ')} {'met' if y == n else 'not met'} ({y} of {n}" + (", " + ", ".join(m.capitalize() for m in miss) + " not supported" if miss else "") + ")"
                for run, y, n, miss in per) + ".")
            agree = re.search(r"Final runs: (\d+) of (\d+) agree", sheet.read_text())
            if agree:
                person.append(f"The owner and the model grader agree on {agree.group(1)} of {agree.group(2)} members.")
    e8_state = ("notmet" if unresolved else person_state if person_state else "ontrack" if cites else "pending")
    row("E8", "Reasoning grounded", "Every citation resolves (code); each member's view follows from its sources (a second AI model checks); the owner reads 3 members per final run",
        e8_state,
        (f"All {len(cites)} cited sources resolve." if cites and not unresolved else f"{len(unresolved)} citations don't resolve." if unresolved else "")
        + (" Model grader: " + "; ".join(graded) + "." if graded else "")
        + (" " + " ".join(person) if person else (f" Owner's reads: {marked} of {total} marked." if marked else " Owner's reads: 3 members per final run, after Dec 8.")))
    row("E9", "A reader can understand the result", "Someone who doesn't follow the Fed states the prediction, the decision and whether it beat the baselines, in 5 minutes",
        *e9_row(peer_trial_results()))
    judged = {"title": "How it's judged",
              "intro": "Nine tests, written down before the final runs and kept fixed. They apply to the official prediction from the final "
                       "runs; the early runs show progress and aren't scored against them. The verdict says the project adds value "
                       "only if the rate call is right and the dissents or the statement beat their baselines, since the market "
                       "already prices the rate.",
              "rows": E,
              "plain": (extra.get("plain") or {}).get("text"),
              "verdict": verdict_block(E, extra)}

    # How the results are kept honest
    frozen = [n for n in meetings if frozen_hash(n)]
    n_runs = sum(len(b["runs"]) for b in out["backtests"]) + sum(len(r["runs"]) for r in runs.values())
    run_names = "; ".join(f"{snap_name(b['snapshot'])}: {len(b['runs'])}" for b in sorted(list(out["backtests"]) + list(runs.values()), key=lambda b: b["snapshot"]))
    honest = [
        ("Inputs frozen before the runs", f"{len(frozen)} of {len(meetings)} input bundles are frozen with a fingerprint ("
         + "; ".join(x for x in (", ".join(snap_name(n) for n in sorted(frozen)),
                                 ", ".join(snap_name(n) + " not yet" for n in sorted(meetings) if n not in frozen)) if x) + "). "
         "Every run records the fingerprint it read. The runner refuses a bundle that isn't frozen unless told to (used only for "
         "rehearsals, which are labeled and never scored). Nothing dated after a bundle's cutoff can enter it."),
        ("The scorer is locked", (f"All {len(scorer_lock.current()['files'])} scoring files are unchanged since the tests were written down."
                                  if not scorer_lock.problems() else "A scoring file has changed since the tests were written down: "
                                  + ", ".join(scorer_lock.problems()) + ".") + " An automated test fails if one changes, so the "
         "scoring can't be adjusted to flatter a result."),
        ("Three kinds of grader", "Code checks what is exact (citations, votes, statement edits). A different AI model checks judgment: "
         "does each member's view follow from what it cites? It sees only what that member saw and must catch planted mismatches, "
         "or its grades aren't trusted. A person checks what only a person can (the owner's reads, a peer trial)."),
        ("Past results can't change", f"Every committed run output (each member's answer, the predictions, statements and run records; "
         f"{results_lock_count()} files so far) is fingerprinted, and an automated test fails if one is edited or deleted. "
         "New meetings only add entries. Before each meeting, a source check confirms the Fed, Reserve Bank and FRED pages "
         "still look the way the collectors expect."),
        ("Every run is kept", f"All {n_runs} full committee runs ({run_names}) are kept, along with the earlier member-by-member pilot and batch runs "
         "and every grading attempt; each run states its code version and token use. "
         "Failures get their own issue before the fix, with results before and after."),
    ]
    cards = {c["key"]: c for c in out["summary"]["cards"]}
    past = [c for k, c in cards.items() if k != "december"]
    past_bits = []
    if "rate" in cards:
        past_bits.append(cards["rate"]["verdict"].replace("Right at 2 of 2 meetings", "right on the rate at both").replace("Right at", "right on the rate at")
                         .replace(": no edge over the market yet.", "").rstrip("."))
    if cards.get("votes", {}).get("tone") in ("tie", "mixed"):
        past_bits.append("on votes it only tied the simple guess that everyone votes with the majority")
    if cards.get("statement", {}).get("tone") == "ahead":
        past_bits.append("on the statement it beat copying the last one")
    past_text = ("; ".join(past_bits) + ".") if past_bits else ""
    if official:
        made = short_date(official["runs"][0]["assembled_at"][:10])
        when = f" on {date_span(fin['last_data_day'], fin['meeting_start'])}" if fin else ""
        kind_note = ("This is the official prediction, committed before the decision." if final else
                     f"This is the early prediction ({made}); the official one comes from the final runs{when}.")
    else:
        kind_note = ""
    mtop = (max(market["probabilities"].items(), key=lambda x: x[1]) if market else None)
    actual_rng = None
    if scored and official and (first.get("decision") or {}).get("target_range"):
        lo, hi = first["decision"]["target_range"]
        shift = move_size(ps["actual_decision"]) - move_size(pred_key)
        actual_rng = [lo + shift, hi + shift]
    answers = opening_answers(day, dec.get("prediction", "Not made yet."), kind_note, ps if scored else None, pred_key, mtop, past_text, actual_rng)
    if judged.get("verdict"):
        pl = extra.get("plain")
        answers[2]["a"] = answers[2]["a"].replace(" Dissents and the statement are scored in “How it scored”.", "") + (
            f" On the votes it {'only tied' if extra.get('vote_tie') else 'beat'} “everyone votes with the majority”"
            + (" (nobody dissented)" if extra.get("no_dissents") else "")
            + f", and its statement {'beat' if (extra.get('E5') or ('',))[0] == 'met' else 'did not beat'} copying the last one."
            + (" But one plain call to the same AI did about as well, at a fraction of the cost." if pl and all(pl["passes"].values()) else ""))
    return {"answers": answers, "limits_short": LIMITS_SHORT, "testing": [{"title": t, "text": x} for t, x in TESTING_CAUGHT],
            "december": dec, "judged": judged,
            "honest": [{"title": t, "text": x} for t, x in honest],
            "decisions": [{"title": t, "text": x} for t, x in DECISIONS],
            "credits": [{"title": t, "text": x} for t, x in CREDITS],
            "use": [{"title": t, "text": x} for t, x in use_it()], "repo_url": REPO_URL}


def summary(backtests: List[dict], headline: dict) -> dict:
    feat = sorted(backtests, key=lambda b: (len(((b["scores"].get(b["runs"][0]["run"]) or {}).get("actual") or {}).get("dissenters", [])),
                                             b["meeting_end"]), reverse=True)
    f = featured_example(feat[0]) if feat else None
    return {"repo": repo_facts(), "featured": f, "steps": flow_steps(f, feat[0]) if f else [],
            "cards": summary_cards(backtests, headline), "key_finding": KEY_FINDING,
            "key_finding_meeting": f["meeting_end"] if f else None,
            "key_finding_segments": key_finding_segments(f) if f else []}


def build(results_dir: Path) -> dict:
    meetings = snap.load_meetings()
    recs = []
    for d in sorted(results_dir.iterdir()):
        if d.is_dir() and d.name in meetings:
            r = meeting_record(d.name, d, results_dir)
            if r:
                recs.append(r)
    backtests = [r for r in recs if r["role"] == "backtest"]
    headline = [r for r in recs if r["role"] == "headline"]
    upcoming = sorted({m["meeting_end"] for m in meetings.values()} - {r["meeting_end"] for r in backtests})
    head_day = headline[0]["meeting_end"] if headline else (upcoming[-1] if upcoming else None)
    variants = sorted(n[len(head_day) + 1:] for n, m in meetings.items() if head_day and m["meeting_end"] == head_day and n != head_day) if head_day else []
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = ""
    out = {"label": cmo.LABEL, "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "code_version": commit, "results_dir": str(results_dir.relative_to(ROOT)) if results_dir.is_relative_to(ROOT) else "external (test)",
            "headline": {"meeting_end": head_day, "variants": variants or ["early", "final"],
                         "variant_info": variant_info(meetings, head_day),
                         "runs_by_variant": {r["variant"] or "main": r for r in headline}},
            "backtests": sorted(backtests, key=lambda r: r["meeting_end"], reverse=True),
            "limitations": limitations(), "notice": NOTICE}
    out["summary"] = summary(out["backtests"], out["headline"])
    out["explainer"] = explainer(out["backtests"], out["headline"])
    out["project"] = project(out, results_dir)
    return out


def main(argv: List[str]) -> Path:
    results_dir = Path(argv[argv.index("--results") + 1]).resolve() if "--results" in argv else ROOT / "results"
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else ROOT / "artifact" / "data.js"
    data = build(results_dir)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("// Generated by scripts/build_artifact_data.py; do not edit by hand.\n"
                   "window.SHADOW_FOMC = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    n_unres = sum(len(b["unresolved_citations"]) for b in data["backtests"])
    print(f"wrote {out} ({out.stat().st_size // 1024} KB): {len(data['backtests'])} backtests, "
          f"headline variants with runs: {sorted(data['headline']['runs_by_variant'])}, unresolved citations: {n_unres}")
    return out


if __name__ == "__main__":
    main(sys.argv[1:])
