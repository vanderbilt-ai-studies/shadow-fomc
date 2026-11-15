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
import pool_runs  # noqa: E402
import score_committee as sc  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402

ROOT = snap.REPO_ROOT
CITE_RE = re.compile(r"\[([a-z_]+:[^\]\s]+)\]")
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
                  "votes_right": votes.get("members_right_on_actual_proposal"), "majority_right": votes.get("baseline1_right"),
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
                      "baseline": f"market {market} of {n}; no change {nochange} of {n}", "verdict": verdict,
                      "detail": [f"{b['meeting_end']}: {s['decision']['D33 (official)']} vs actual {s['actual']['decision']}" for b, s in scored]})
        stored = [x for x in (stored_round_votes(b["snapshot"]) for b, _ in scored) if x]
        fm = sum(int(s["votes"]["members_right_on_actual_proposal"].split()[0]) for _, s in scored)
        fb = sum(int(s["votes"]["baseline1_right"].split()[0]) for _, s in scored)
        fn = sum(int(s["votes"]["members_right_on_actual_proposal"].split()[-1]) for _, s in scored)
        sm, sb, sn = (sum(x[k] for x in stored) for k in ("model", "majority", "n")) if stored else (None, None, None)
        actual_d = sum(len(s["actual"]["dissenters"]) for _, s in scored)
        caught = sum(len(set(s["actual"]["dissenters"]) & set(s["votes"]["predicted_dissenters"])) for _, s in scored)
        rel = lambda a, b: "beats" if a > b else ("ties" if a == b else "trails")  # noqa: E731
        verdict = ((f"The simple 'everyone votes with the majority' baseline beats the model on stored member votes ({sb} vs {sm} of {sn}). "
                    if stored and sb > sm else f"On stored member votes the model {rel(sm, sb)} the majority baseline ({sm} vs {sb} of {sn}). " if stored else "")
                   + f"In the fresh runs the model {rel(fm, fb)} it ({fm} vs {fb} of {fn}).")
        cards.append({"key": "votes", "title": "Votes and dissents",
                      "tone": "behind" if (stored and sb > sm) or fm < fb else ("tie" if fm == fb else "ahead"), "model": f"{fm} of {fn} votes; {caught} of {actual_d} real dissents caught",
                      "baseline": f"majority {fb} of {fn}" + (f"; stored round: model {sm} vs majority {sb} of {sn}" if stored else ""),
                      "verdict": verdict, "detail": [f"{b['meeting_end']}: missed {', '.join(s['votes']['misses']) or 'none'}" for b, s in scored]})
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
                          "tone": "mixed" if won and lost else ("ahead" if won else "behind"), "model": f"closer on {len(won)} of {total} horizons",
                          "baseline": "repeat the last projections", "partial": dots[0][1]["note"],
                          "verdict": (f"Mixed: closer for {', '.join(won) or 'none'}; further for {', '.join(lost) or 'none'}." if won and lost else
                                      "Closer at every horizon." if won and not lost else "Not closer at any horizon."),
                          "detail": [f"{b['meeting_end']}: median {dd['simulated_median']} vs actual {dd['actual_median']}" for b, dd in dots]})
    runs = headline.get("runs_by_variant") or {}
    if runs:
        v = "final" if "final" in runs else sorted(runs)[0]
        P = runs[v].get("pooled") or {}
        ps = P.get("score") or {}
        cards.insert(0, {"key": "december", "title": "Headline prediction", "meeting_end": headline["meeting_end"], "status": "ready",
                      "tone": "pending" if not ps.get("available") else ("ahead" if ps["decision_right"] else "behind"),
                      "model": f"{P.get('decision')} ({v} runs, {P.get('pooled_split')})",
                      "baseline": "scored after the decision" if not ps.get("available") else f"actual {ps['actual_decision']}",
                      "verdict": ("Prediction committed; score pending." if not ps.get("available") else
                                  ("Right." if ps["decision_right"] else "Wrong.")), "mock": bool(runs[v].get("mock"))})
    else:
        cards.insert(0, {"key": "december", "title": "Headline prediction", "meeting_end": headline.get("meeting_end"), "status": "pending", "tone": "pending",
                      "model": "Pending", "baseline": "", "verdict": "Predictions are committed before the 2 p.m. ET announcement, then scored."})
    return cards


def summary(backtests: List[dict], headline: dict) -> dict:
    feat = sorted(backtests, key=lambda b: (len(((b["scores"].get(b["runs"][0]["run"]) or {}).get("actual") or {}).get("dissenters", [])),
                                             b["meeting_end"]), reverse=True)
    f = featured_example(feat[0]) if feat else None
    sc_ = (f or {}).get("score", {})
    parts = []
    if sc_.get("false_dissents"):
        parts.append(f"predicted {', '.join(sc_['false_dissents'])} would dissent (did not)")
    if sc_.get("missed_dissents"):
        parts.append(f"predicted {', '.join(sc_['missed_dissents'])} would not (did)")
    return {"repo": repo_facts(), "featured": f, "cards": summary_cards(backtests, headline),
            "key_finding": KEY_FINDING,
            "key_finding_evidence": (f"At the {long_date(f['meeting_end'])} meeting the model {' and '.join(parts)}." if parts else "")}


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
            "limitations": limitations()}
    out["summary"] = summary(out["backtests"], out["headline"])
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
