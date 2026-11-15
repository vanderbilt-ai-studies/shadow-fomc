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
    return {"label": cmo.LABEL, "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "code_version": commit, "results_dir": str(results_dir.relative_to(ROOT)) if results_dir.is_relative_to(ROOT) else "external (test)",
            "headline": {"meeting_end": head_day, "variants": variants or ["early", "final"],
                         "variant_info": variant_info(meetings, head_day),
                         "runs_by_variant": {r["variant"] or "main": r for r in headline}},
            "backtests": sorted(backtests, key=lambda r: r["meeting_end"], reverse=True),
            "limitations": limitations()}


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
