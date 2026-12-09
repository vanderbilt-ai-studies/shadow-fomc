#!/usr/bin/env python3
"""Plain-model baseline (D50, #26): the same task without the committee, for every meeting.

One call to the same model the members run on reads the same inputs the committee reads (the snapshot's shared
briefing and every voter's digest), with no member skills, no Chair rule and no second calls. It predicts the
decision, each voter's vote and dissent likelihood, the dissents and the statement. It is committed before the
decision with the committee runs and scored on E3-E5 beside them; the committee adds something over the plain
model only where it beats it on the same criterion.

Usage:
    python3 scripts/plain_baseline.py prepare <snapshot> [<out-dir>]   # default out: results/<snapshot>/plain-baseline
    python3 scripts/plain_baseline.py check <snapshot> [<out-dir>]
    python3 scripts/plain_baseline.py record <snapshot> [<out-dir>] --model=<id> --tokens=<n>
    python3 scripts/plain_baseline.py score <snapshot> [<out-dir>] [--md <out.md>]

The model call itself is made by the orchestrating agent (one general-purpose subagent, told to read ALL of
packet.md, in parts with offset/limit since one Read call truncates it, and write prediction.json and statement.md
into the out folder). One call per meeting: no retries to pick a better
answer. A malformed output is kept and labeled failed; one labeled rerun is allowed (#26).
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_member_output as cmo  # noqa: E402
import market_pricing as mp  # noqa: E402
import runner  # noqa: E402
import score_committee as sc  # noqa: E402  (imported, never edited: scorer lock #18)
import score_member_runs as smr  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402

LABEL = cmo.LABEL
PROPOSALS = cmo.PROPOSALS

INSTRUCTIONS = """## Your task (plain-model baseline)

You are NOT one of the members. Using only the material in this packet, predict what the real Federal Open Market
Committee will do at this meeting. Do not use anything you know from outside this packet about events after its
cutoff dates; if you notice you are relying on outside knowledge, say so in `reasoning`.

Write exactly two files into the output folder you were given:

1. `prediction.json`:
```json
{
  "snapshot": "<snapshot name>",
  "decision": {"action": "raise | hold | lower", "change_bp": 0 | 25 | 50},
  "vote": {"for": <int>, "against": <int>},
  "dissents": [{"name": "<voter's full name as listed>", "type": "rate | guidance", "lean": "hawkish | dovish"}],
  "members": {
    "<each voter's full name, exactly as listed>": {
      "voting_rule": {"lower_50": "yes|no", "lower_25": "yes|no", "hold": "yes|no", "raise_25": "yes|no", "raise_50": "yes|no"},
      "dissent_likelihood": {"lower_50": 0-100, "lower_25": 0-100, "hold": 0-100, "raise_25": 0-100, "raise_50": 0-100}
    }
  },
  "reasoning": "<at most 200 words: why this decision, vote and dissents>",
  "citations": ["<item ids from the packet that your reasoning relies on>"],
  "label": "Simulation — not statements by Federal Reserve officials."
}
```
`voting_rule` says how each voter would vote if the Chair proposed that option; `dissent_likelihood` is the percent
chance they dissent on it. The vote count and dissents must match the voting rules on your predicted decision.

2. `statement.md`: the full post-meeting statement as you expect it to read. Start from the previous statement in this
packet and keep its format, including the vote line ("The Federal Open Market Committee approved the following
statement for release by a N – M vote:"). Change only the sentences you expect the Committee to change. End with a
blank line and the line: Simulation — not statements by Federal Reserve officials.
"""


def default_out(snapshot: str) -> Path:
    return snap.REPO_ROOT / "results" / snapshot / "plain-baseline"


def build_packet(snapshot: str) -> str:
    folder = snap.REPO_ROOT / "data" / "digests" / snapshot
    manifest = snap.read_manifest(snap.SNAPSHOTS_DIR / snapshot)
    voters = runner.roster(snapshot)["voters"]
    head = (f"# PLAIN-MODEL BASELINE PACKET — snapshot `{snapshot}`\n\n"
            f"Meeting {manifest['meeting'].get('meeting_start')} to {manifest['meeting'].get('meeting_end')}. "
            f"Cutoffs: Fed communication {manifest['cutoffs']['fed_communication'][:10]}, data {manifest['cutoffs']['data'][:10]}.\n\n"
            "Voters at this meeting (use these exact names):\n" + "\n".join(f"- {v}" for v in voters) + "\n")
    digests = [f"## Evidence for {v}\n\n" + (folder / f"{runner.surname(v)}.md").read_text().strip() for v in voters]
    body = "\n\n".join([head, INSTRUCTIONS.strip(), (folder / "briefing.md").read_text().strip()] + digests) + "\n"
    # Attempt 1 in December read only part of its packet (#26): say up front how long it is.
    n = body.count("\n") + 2
    return body.replace(head, head + f"\nThis packet is {n} lines long. Read all of it, in parts if needed, before predicting.\n", 1)


def prepare(snapshot: str, out: Path) -> str:
    h = runner.verify(snapshot, allow_unfrozen=False)  # refuses an unfrozen snapshot (no hindsight, E1)
    out.mkdir(parents=True, exist_ok=True)
    if (out / "prediction.json").exists():
        raise SystemExit(f"{out} already has a prediction; every attempt is kept, so use a new folder for a labeled rerun")
    text = build_packet(snapshot)
    (out / "packet.md").write_text(text)
    (out / "snapshot-hash.txt").write_text(h + "\n")
    print(f"wrote {out / 'packet.md'} (≈ {len(text) // 4:,} tokens; snapshot {h[:16]}…)")
    return h


def problems(snapshot: str, out: Path) -> List[str]:
    p: List[str] = []
    try:
        pred = json.loads((out / "prediction.json").read_text())
    except Exception as e:  # noqa: BLE001
        return [f"prediction.json unreadable: {e}"]
    voters = runner.roster(snapshot)["voters"]
    key = cmo.proposal_key(pred.get("decision") or {})
    if key is None:
        p.append(f"decision is not one of {', '.join(PROPOSALS)}: {pred.get('decision')}")
    members = pred.get("members") or {}
    if sorted(members) != sorted(voters):
        p.append(f"members must be exactly the voters; missing {sorted(set(voters) - set(members))}, "
                 f"extra {sorted(set(members) - set(voters))}")
    for name, m in members.items():
        rule, lik = m.get("voting_rule") or {}, m.get("dissent_likelihood") or {}
        if set(rule) != set(PROPOSALS) or any(v not in ("yes", "no") for v in rule.values()):
            p.append(f"{name}: voting_rule needs yes/no for each of {', '.join(PROPOSALS)}")
        if set(lik) != set(PROPOSALS) or any(not isinstance(v, (int, float)) or not 0 <= v <= 100 for v in lik.values()):
            p.append(f"{name}: dissent_likelihood needs 0-100 for each of {', '.join(PROPOSALS)}")
    vote = pred.get("vote") or {}
    if vote.get("for", -1) + vote.get("against", -1) != len(voters):
        p.append(f"vote {vote} doesn't add up to {len(voters)} voters")
    ds = pred.get("dissents") or []
    for d in ds:
        if d.get("name") not in voters or not sc.classified(d):
            p.append(f"dissent not a voter with a type (rate/guidance) and lean (hawkish/dovish): {d}")
    if key and not p:
        no = sorted(n for n, m in members.items() if m["voting_rule"][key] == "no")
        if no != sorted(d["name"] for d in ds) or vote.get("against") != len(no):
            p.append(f"dissents and vote don't match the voting rules on {key}: rules say no from {no}")
    if pred.get("label") != LABEL:
        p.append("label missing")
    st = out / "statement.md"
    if not st.exists() or "approved the following statement" not in st.read_text():
        p.append("statement.md missing or without the vote line")
    return p


def record(snapshot: str, out: Path, model: str, tokens: Optional[int]) -> None:
    probs = problems(snapshot, out)
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=snap.REPO_ROOT, capture_output=True, text=True).stdout.strip()
    run = {"snapshot": snapshot, "kind": "plain-baseline (D50)", "snapshot_hash": (out / "snapshot-hash.txt").read_text().strip(),
           "code_version": commit, "model": model, "tokens": tokens, "calls": 1,
           "recorded_at": datetime.now(snap.ET).replace(microsecond=0).isoformat(),
           "check": "pass" if not probs else probs, "label": LABEL}
    (out / "run.json").write_text(json.dumps(run, indent=1) + "\n")
    print(f"recorded {out / 'run.json'}: check {'pass' if not probs else 'FAILED'}")
    for x in probs:
        print("  - " + x)


def score(snapshot: str, out: Path) -> dict:
    """E3-E5 for the plain model, with the same actual outcome, baselines and functions as score_committee.py."""
    meeting = snap.load_meetings()[snapshot]
    rec = smr.actual(meeting["meeting_end"])
    if rec is None:
        raise SystemExit(f"no later snapshot holds the {meeting['meeting_end']} vote record yet")
    pred = json.loads((out / "prediction.json").read_text())
    act_key = smr.key_for(rec["change"])
    dissenters = {d["name"] for d in rec["dissents"]}
    rates = smr.baseline_rates(snapshot)
    key = cmo.proposal_key(pred["decision"])
    rows = []
    for name, m in pred["members"].items():
        dissented = name in dissenters
        on_actual = cmo.vote_on(m, act_key)
        prob = cmo.dissent_probability(m, act_key)
        rows.append({"ok": on_actual == ("no" if dissented else "yes"), "member": name,
                     "brier": None if prob is None else smr.brier_fn(prob, dissented)})
    mean = lambda xs: round(sum(xs) / len(xs), 3) if xs else None  # noqa: E731
    m = mp.latest(meeting["meeting_end"])
    out_ = {"snapshot": snapshot, "kind": "plain-baseline (D50)",
            "actual": {"decision": act_key, "vote": f"{rec['vote_for']}-{rec['vote_against']}", "dissenters": sorted(dissenters)},
            "decision": {"plain_model": key, "right": key == act_key,
                         "market_most_likely": m["most_likely"] if m else None,
                         "market_probability_on_actual": m["probabilities"].get(act_key, 0.0) if m else None},
            "votes": {"predicted": f"{pred['vote']['for']}-{pred['vote']['against']}",
                      "predicted_dissenters": sorted(d["name"] for d in pred.get("dissents", [])),
                      "members_right_on_actual_proposal": f"{sum(r['ok'] for r in rows)} of {len(rows)}",
                      "brier": mean([r["brier"] for r in rows if r["brier"] is not None]),
                      "misses": [r["member"] for r in rows if not r["ok"]],
                      "baseline_rates": {k: rates[k] for k in ("base_rate", "repeat_rate", "fresh_rate") if k in rates}},
            "dissent_types": sc.dissent_types(pred.get("dissents", []), rec["dissents"])}
    try:
        out_["statement"] = stmt.score(snapshot, out)
    except SystemExit as e:
        out_["statement"] = {"error": str(e)}
    return out_


def markdown(r: dict) -> str:
    d, v, s = r["decision"], r["votes"], r.get("statement", {})
    lines = [f"# Plain-model baseline score — {r['snapshot']} (D50)", "",
             "Same model and inputs as the committee, one call, no member skills, Chair rule or second calls.", "",
             f"- **Decision:** predicted {d['plain_model']}, actual {r['actual']['decision']}: {'right' if d['right'] else 'wrong'}"
             + (f" (market had {d['market_probability_on_actual']:g}% on the actual outcome)" if d.get("market_probability_on_actual") is not None else ""),
             f"- **Vote:** predicted {v['predicted']}, actual {r['actual']['vote']}; dissenters predicted "
             f"{', '.join(v['predicted_dissenters']) or 'none'}, actual {', '.join(r['actual']['dissenters']) or 'none'}",
             f"- **Members right on the actual proposal:** {v['members_right_on_actual_proposal']}; dissent Brier {v['brier']}"]
    if "error" in s:
        lines.append(f"- **Statement:** not scored ({s['error']})")
    elif s:
        lines.append(f"- **Statement:** changed-sentence precision {s['changed_precision']}, recall {s['changed_recall']}; "
                     f"word similarity {s['word_similarity']} vs copy-last {s['copy_last_baseline_similarity']}")
    return "\n".join(lines + ["", f"*{LABEL}*", ""])


def main(argv: List[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    flags = {a.split("=", 1)[0]: (a.split("=", 1)[1] if "=" in a else True) for a in argv if a.startswith("--")}
    if len(args) < 2 or args[0] not in ("prepare", "check", "record", "score"):
        print(__doc__)
        return 2
    cmd, snapshot = args[0], args[1]
    out = Path(args[2]) if len(args) > 2 and not args[2].endswith(".md") else default_out(snapshot)
    if cmd == "prepare":
        prepare(snapshot, out)
    elif cmd == "check":
        probs = problems(snapshot, out)
        print("check: pass" if not probs else "check: FAILED\n  " + "\n  ".join(probs))
        return 1 if probs else 0
    elif cmd == "record":
        record(snapshot, out, str(flags.get("--model", "")), int(flags["--tokens"]) if "--tokens" in flags else None)
    elif cmd == "score":
        r = score(snapshot, out)
        md = argv[argv.index("--md") + 1] if "--md" in argv else None
        if md:
            Path(md).write_text(markdown(r))
        (out / "score.json").write_text(json.dumps(r, indent=1) + "\n")
        print(markdown(r))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
