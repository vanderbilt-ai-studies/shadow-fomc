#!/usr/bin/env python3
"""Meeting runner support (issue #9, D29, D32). The model calls themselves are made by the orchestrating
agent following .claude/skills/meeting-runner/SKILL.md; this script does every deterministic step.

Usage:
    python3 scripts/runner.py prepare  <snapshot> <run-dir> [--allow-unfrozen]
        verify the snapshot, build one member packet per voter (round 1)
    python3 scripts/runner.py chair    <snapshot> <run-dir>
        after round 1: build the Chair packet (D32)
    python3 scripts/runner.py second   <snapshot> <run-dir>
        after the Chair: list members whose rule is unclear for the proposal (D29); build their packets
    python3 scripts/runner.py decision <snapshot> <run-dir>
        after second calls: derive votes, write decision.json for the statement writer
    python3 scripts/runner.py assemble <snapshot> <run-dir> [--kind prediction|rehearsal|backtest] [--allow-unfrozen] [--model=<model id>]
        after the statement: write prediction.json, transcript.md, statement.diff, run.json

Run-dir layout: members/<surname>/{packet.md,out/}, members/<surname>/second/{packet.md,out/},
chair/{packet.md,out/}, statement/{decision.json,packet.md,out/}, plus the assembled files.
"""

from __future__ import annotations

import json
import re
import statistics
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_run_packet as brp  # noqa: E402
import chair as chair_mod  # noqa: E402
import check_member_output as cmo  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402

LABEL = cmo.LABEL


def roster(snapshot: str) -> dict:
    return json.loads((snap.SNAPSHOTS_DIR / snapshot / "items" / "fed_records" / "roster.json").read_text())


def surname(name: str) -> str:
    return name.split()[-1].lower()


def verify(snapshot: str, allow_unfrozen: bool) -> str:
    d = snap.SNAPSHOTS_DIR / snapshot
    meeting = snap.load_meetings()[snapshot]
    frozen = (d / snap.FROZEN).exists()
    if not frozen and not allow_unfrozen:
        raise SystemExit(f"{snapshot} is not frozen; freeze it first (or pass --allow-unfrozen for a test)")
    problems = snap.verify(d, meeting) if frozen else snap.validate(d, meeting)
    if problems:
        raise SystemExit("snapshot check failed:\n  " + "\n  ".join(problems))
    return json.loads((d / snap.FROZEN).read_text())["sha256"] if frozen else "UNFROZEN:" + snap.snapshot_hash(d)


def runs_map(run_dir: Path, voters) -> Path:
    path = run_dir / "chair" / "runs.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({surname(v): str(run_dir / "members" / surname(v) / "out") for v in voters}, indent=1))
    return path


def prepare(snapshot: str, run_dir: Path, allow_unfrozen: bool):
    h = verify(snapshot, allow_unfrozen)
    for v in roster(snapshot)["voters"]:
        m = run_dir / "members" / surname(v)
        (m / "out").mkdir(parents=True, exist_ok=True)
        (m / "packet.md").write_text(brp.build(snapshot, surname(v)))
    (run_dir / "snapshot-hash.txt").write_text(h + "\n")
    print(f"prepared {len(roster(snapshot)['voters'])} member packets in {run_dir}/members (snapshot {h[:16]}…)")


def chair(snapshot: str, run_dir: Path):
    """D33 (official) and D32 (comparison) from the same first-round outputs; no model call."""
    voters = roster(snapshot)["voters"]
    rm = runs_map(run_dir, voters)
    out = run_dir / "chair" / "out"
    out.mkdir(parents=True, exist_ok=True)
    res = chair_mod.decide(snapshot, rm)
    (out / "proposal.json").write_text(json.dumps(res["proposal"], indent=1))
    (out / "comparison.json").write_text(json.dumps(res["comparison"], indent=1))
    c = res["comparison"]
    (out / "reasoning.md").write_text(
        f"Chair rule D33 (official): **{c['D33']['proposal_key']}**, {c['D33']['how']}; preferred-policy counts "
        f"{c['D33']['preference_counts']}; expected vote {c['D33']['expected_vote']['for']}-{c['D33']['expected_vote']['against']}.\n\n"
        f"Comparison rule D32 (broadest support): **{c['D32']['proposal_key']}**, expected vote "
        f"{c['D32']['expected_vote']['for']}-{c['D32']['expected_vote']['against']}.\n\n{LABEL}\n")
    print(f"D33 (official): {c['D33']['proposal_key']} ({c['D33']['how']}); D32 (comparison): {c['D32']['proposal_key']}")


def proposal(run_dir: Path) -> dict:
    return json.loads((run_dir / "chair" / "out" / "proposal.json").read_text())


def second(snapshot: str, run_dir: Path):
    key = proposal(run_dir)["proposal_key"]
    need = []
    for v in roster(snapshot)["voters"]:
        p = json.loads((run_dir / "members" / surname(v) / "out" / "prediction.json").read_text())
        if cmo.vote_on(p, key) == "unclear":
            need.append(v)
            s = run_dir / "members" / surname(v) / "second"
            (s / "out").mkdir(parents=True, exist_ok=True)
            pr = proposal(run_dir)["proposal"]
            text = brp.build(snapshot, surname(v)) + (
                f"\n\n## SECOND CALL (D29)\nThe Chair has proposed: **{key}** (target range {pr['target_range']}). Your first-round "
                "rule was `unclear` for this proposal. Decide your vote on it now and write prediction.json as before, "
                "with `voting_rule` and `dissent_likelihood` updated for this proposal.\n")
            (s / "packet.md").write_text(text)
    log = {"proposal": key, "second_calls": need, "first_round_members": len(roster(snapshot)["voters"])}
    (run_dir / "second-calls.json").write_text(json.dumps(log, indent=1))
    print(f"proposal {key}: {len(need)} second call(s) needed" + (f": {', '.join(need)}" if need else ""))


def final_vote(run_dir: Path, v: str, key: str) -> tuple:
    second = run_dir / "members" / surname(v) / "second" / "out" / "prediction.json"
    src = second if second.exists() else run_dir / "members" / surname(v) / "out" / "prediction.json"
    p = json.loads(src.read_text())
    return cmo.vote_on(p, key), p, ("second call" if second.exists() else "rule")


def decision(snapshot: str, run_dir: Path):
    pr = proposal(run_dir)
    key = pr["proposal_key"]
    votes, dissents = {}, []
    for v in roster(snapshot)["voters"]:
        vote, p, how = final_vote(run_dir, v, key)
        if vote == "unclear":
            raise SystemExit(f"{v} is still unclear on {key}; run the second call first")
        votes[v] = vote
        if vote == "no":
            pref = p.get("policy_preference") or {}
            ds = p.get("dissent_statement") or {}
            dissents.append({"name": v, "preferred": f"{pref.get('action')} the target range by {pref.get('change_bp', 0)} basis points",
                             "type": ds.get("type"), "lean": ds.get("lean")})
    dec = {"proposal_key": key, "target_range": pr["proposal"]["target_range"],
           "vote_for": sum(x == "yes" for x in votes.values()), "vote_against": sum(x == "no" for x in votes.values()),
           "dissents": dissents, "statement_guidance": pr.get("statement_guidance"), "votes": votes}
    (run_dir / "statement" / "out").mkdir(parents=True, exist_ok=True)
    (run_dir / "statement" / "decision.json").write_text(json.dumps(dec, indent=1))
    (run_dir / "statement" / "packet.md").write_text(stmt.packet(snapshot, dec))
    print(f"decision: {key}, vote {dec['vote_for']}-{dec['vote_against']}; statement packet ready")


def git_commit() -> str:
    return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=snap.REPO_ROOT, capture_output=True, text=True).stdout.strip()


def assemble(snapshot: str, run_dir: Path, kind: str, allow_unfrozen: bool, model: str = ""):
    h = verify(snapshot, allow_unfrozen)
    meeting = snap.load_meetings()[snapshot]
    dec = json.loads((run_dir / "statement" / "decision.json").read_text())
    pr = proposal(run_dir)
    problems = stmt.check(snapshot, dec, run_dir / "statement" / "out")
    hard = [x for x in problems if not x.startswith("INFO")]
    dots, members, transcript = {}, {}, [f"# Transcript — {snapshot} ({kind})", "", LABEL, ""]
    for v in roster(snapshot)["voters"]:
        vote, p, how = final_vote(run_dir, v, dec["proposal_key"])
        lik = (p.get("dissent_likelihood") or {}).get(dec["proposal_key"])
        members[v] = {"vote": vote, "how": how, "dissent_likelihood": lik,
                      "preferred": cmo.proposal_key(p.get("policy_preference") or {}),
                      "dissent": p.get("dissent_statement") if vote == "no" else None,
                      "profile_version": p.get("profile_version")}
        if p.get("dots"):
            dots[v] = p["dots"]
        r = run_dir / "members" / surname(v) / "out" / "reasoning.md"
        transcript += [f"## {v}", "", r.read_text().strip() if r.exists() else "(no reasoning file)", ""]
    medians = {}
    if dots:
        for h_ in sorted({k for d in dots.values() for k in d}):
            vals = [d[h_] for d in dots.values() if isinstance(d.get(h_), (int, float))]
            if vals:
                medians[h_] = statistics.median(vals)
    chair_reason = run_dir / "chair" / "out" / "reasoning.md"
    transcript += ["## Chair's proposal", "", chair_reason.read_text().strip() if chair_reason.exists() else "", ""]
    pred = {"snapshot": snapshot, "kind": kind, "label": LABEL,
            "decision": {"proposal_key": dec["proposal_key"], "target_range": dec["target_range"]},
            "vote": {"for": dec["vote_for"], "against": dec["vote_against"]},
            "votes": members, "dissents": dec["dissents"],
            "dots": {"by_member": dots, "median": medians, "partial": f"{len(dots)} voters; participant count known once the SEP is released (D38)"} if meeting.get("sep") else None,
            "chair": {"expected_vote": pr.get("expected_vote"), "close_call": pr.get("close_call"),
                      "chair_view_used": pr.get("chair_view_used")}}
    (run_dir / "prediction.json").write_text(json.dumps(pred, indent=1))
    (run_dir / "transcript.md").write_text("\n".join(transcript) + "\n")
    for f in ("statement.md", "statement.diff"):
        src = run_dir / "statement" / "out" / f
        if src.exists():
            head = ("REHEARSAL — not a prediction; never scored (D15).\n\n" if f.endswith(".md") else
                    "# REHEARSAL — not a prediction; never scored (D15).\n") if kind == "rehearsal" else ""
            (run_dir / f).write_text(head + src.read_text())
    sc = json.loads((run_dir / "second-calls.json").read_text()) if (run_dir / "second-calls.json").exists() else {}
    run = {"snapshot": snapshot, "snapshot_hash": h, "kind": kind, "code_version": git_commit(),
           "assembled_at": datetime.now(snap.ET).replace(microsecond=0).isoformat(),
           "profile_versions": {v: m["profile_version"] for v, m in members.items()},
           "second_calls": sc.get("second_calls", []), "statement_check": problems, "label": LABEL}
    if model:  # which AI model wrote the members (recorded from Dec 2026 on; earlier runs don't have it)
        run["model"] = model
    (run_dir / "run.json").write_text(json.dumps(run, indent=1))
    print(f"assembled {run_dir}: {dec['proposal_key']} {dec['vote_for']}-{dec['vote_against']}; "
          f"second calls: {len(run['second_calls'])}; statement check: {'pass' if not hard else hard}")
    return 1 if hard else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    allow = "--allow-unfrozen" in flags
    kind = next((f.split("=", 1)[1] for f in flags if f.startswith("--kind=")), "prediction")
    model = next((f.split("=", 1)[1] for f in flags if f.startswith("--model=")), "")
    if len(args) != 3:
        print(__doc__)
        sys.exit(2)
    cmd, snapshot, run_dir = args[0], args[1], Path(args[2])
    if cmd == "prepare":
        prepare(snapshot, run_dir, allow)
    elif cmd == "chair":
        chair(snapshot, run_dir)
    elif cmd == "second":
        second(snapshot, run_dir)
    elif cmd == "decision":
        decision(snapshot, run_dir)
    elif cmd == "assemble":
        sys.exit(assemble(snapshot, run_dir, kind, allow, model))
    else:
        print(__doc__)
        sys.exit(2)
