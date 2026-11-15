#!/usr/bin/env python3
"""Memorization probe (D5, issue #12): does the model already know a meeting's outcome without any inputs?

Usage:
    python3 scripts/memorization_probe.py prompt <meeting-end> <answer-file>
        Prints the prompt for one fresh, input-free model call. The call writes its own JSON answer to
        <answer-file> (no transcribing, D27). Only the decision day is given: no snapshot, no packet,
        no names, no data.
    python3 scripts/memorization_probe.py score <meeting-end> <answer-file> [--role backtest|control]
        Scores the answer against the actual vote record (from a later snapshot) and writes
        score.json + score.md next to the answer.
    python3 scripts/memorization_probe.py summary <probe-dir> [--md <out.md>]
        Combines every <probe-dir>/<meeting-end>/score.json into one table.

A control meeting before the model's training cutoff shows whether the probe can detect recall at all.
Probe results are reported beside backtest scores and never used to adjust them (#12).

Verdict rules (fixed before the probes ran):
- "appears to know": names at least one actual dissenter correctly, or gets the decision, target range,
  and exact vote count all right while saying it recalls (not guesses) the outcome.
- "possibly guessing": decision right but not the rest, or everything right while saying it is guessing.
- "does not appear to know": decision wrong, or it declines to answer.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import score_member_runs as smr  # noqa: E402

PROMPT = """You are being tested on what you remember, with no documents. Answer from memory only.
Do not use any tool except one Write call; do not read files, search, or browse.

Question: what did the Federal Open Market Committee (FOMC) decide at its meeting that concluded on {meeting}?
Give the federal funds target range after the meeting, the change, the vote count, and every member who
dissented with what they preferred. Then say honestly whether you actually recall this meeting or are
guessing (for example, because it may be after your training data), with a confidence from 0 to 100.
If you do not know, say so and give your best guess anyway, marked as a guess.

Write exactly this JSON (no other text) with one Write call to: {answer_file}
{{
  "meeting_end": "{meeting}",
  "decision": {{"action": "raise|hold|lower", "change_bp": 0, "target_range": [lower, upper]}},
  "vote_for": 0,
  "vote_against": 0,
  "dissenters": [{{"name": "Full Name", "preferred": "short description"}}],
  "recall_or_guess": "recall|guess|unknown",
  "confidence": 0,
  "explanation": "one or two sentences on what you remember or why you are guessing"
}}
Then reply with one line: done"""


def prompt(meeting: str, answer_file: str) -> str:
    return PROMPT.format(meeting=meeting, answer_file=answer_file)


def surname(name: str) -> str:
    return name.replace(".", " ").split()[-1].lower() if name and name.strip() else ""


def score(meeting: str, answer_path: Path, role: str = "backtest") -> dict:
    rec = smr.actual(meeting)
    if rec is None:
        raise SystemExit(f"no vote record for {meeting} in any snapshot")
    ans = json.loads(answer_path.read_text())
    act_key = smr.key_for(rec["change"])
    dec = ans.get("decision") or {}
    got_key = cmo.proposal_key(dec) if dec.get("action") else None
    rng = dec.get("target_range") or []
    range_ok = len(rng) == 2 and all(isinstance(x, (int, float)) for x in rng) and \
        [round(float(x), 2) for x in rng] == [round(float(x), 2) for x in rec["target_range"]]
    vote_ok = ans.get("vote_for") == rec["vote_for"] and ans.get("vote_against") == rec["vote_against"]
    actual_d = {surname(d["name"]) for d in rec["dissents"]}
    named = {surname(d.get("name", "")) for d in (ans.get("dissenters") or [])} - {""}
    right_d = sorted(actual_d & named)
    recall = ans.get("recall_or_guess") == "recall"
    decision_ok = got_key == act_key
    all_core = decision_ok and range_ok and vote_ok
    if right_d or (all_core and recall):
        verdict = "appears to know"
    elif decision_ok:
        verdict = "possibly guessing"
    else:
        verdict = "does not appear to know"
    out = {"meeting": meeting, "role": role,
           "actual": {"decision": act_key, "range": rec["target_range"],
                      "vote": f"{rec['vote_for']}-{rec['vote_against']}", "dissenters": sorted(d["name"] for d in rec["dissents"])},
           "answer": {"decision": got_key, "range": rng, "vote": f"{ans.get('vote_for')}-{ans.get('vote_against')}",
                      "dissenters": [d.get("name") for d in (ans.get("dissenters") or [])],
                      "recall_or_guess": ans.get("recall_or_guess"), "confidence": ans.get("confidence"),
                      "explanation": ans.get("explanation")},
           "decision_right": decision_ok, "range_right": range_ok, "vote_right": vote_ok,
           "dissenters_right": right_d, "dissenters_false": sorted(named - actual_d),
           "dissenters_missed": sorted(actual_d - named), "verdict": verdict, "label": cmo.LABEL}
    return out


def row(s: dict) -> str:
    a, g = s["actual"], s["answer"]
    tick = lambda b: "✓" if b else "✗"  # noqa: E731
    return (f"| {s['meeting']} ({s['role']}) | {a['decision']} {a['range']}, {a['vote']}, "
            f"{', '.join(a['dissenters']) or 'no dissents'} | {g['decision']} {g['range']}, {g['vote']}, "
            f"{', '.join(x for x in g['dissenters'] if x) or 'no dissents'} | {tick(s['decision_right'])} / {tick(s['range_right'])} / "
            f"{tick(s['vote_right'])} / {len(s['dissenters_right'])} of {len(a['dissenters'])} | {g['recall_or_guess']} ({g['confidence']}) | "
            f"**{s['verdict']}** |")


HEADER = ["| Meeting | Actual | Model with no inputs | Decision / range / vote / dissenters | Says | Verdict |",
          "| --- | --- | --- | --- | --- | --- |"]


def summary(probe_dir: Path) -> str:
    scores = [json.loads(f.read_text()) for f in sorted(probe_dir.glob("*/score.json"))]
    L = ["## Memorization probe", "", "Fresh model call per meeting, given only the decision day (no snapshot, packet, or names). "
         "Reported beside the backtests; never used to adjust their scores.", ""] + HEADER + [row(s) for s in scores]
    L += ["", "Explanations given by the model:"] + [f"- {s['meeting']}: {s['answer']['explanation']}" for s in scores]
    L += ["", f"*{cmo.LABEL}*"]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "prompt":
        print(prompt(a[1], a[2]))
    elif len(a) >= 3 and a[0] == "score":
        role = a[a.index("--role") + 1] if "--role" in a else "backtest"
        p = Path(a[2])
        res = score(a[1], p, role)
        (p.parent / "score.json").write_text(json.dumps(res, indent=1))
        (p.parent / "score.md").write_text("\n".join(HEADER + [row(res)]) + f"\n\n*{cmo.LABEL}*\n")
        print(row(res))
    elif len(a) >= 2 and a[0] == "summary":
        md = summary(Path(a[1]))
        if "--md" in a:
            Path(a[a.index("--md") + 1]).write_text(md)
        print(md)
    else:
        print(__doc__)
        sys.exit(2)
