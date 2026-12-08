#!/usr/bin/env python3
"""Model grader for grounded reasoning (E8, issue #17, D44 proposed).

Code already checks that every citation resolves (AC3). This script prepares the judgment in between:
for each member of a run, does its stated economy view and preferred policy follow from the evidence
lines it cites? The grading itself is done by fresh-context grader subagents (see
.claude/skills/reasoning-grader/SKILL.md); this script does every deterministic step.

Each grader packet holds cases: a member's claim plus only the evidence lines, from the packet that
member saw, tagged with the ids the claim cites. Each batch also carries planted mismatches (one
member's claim paired with another member's evidence); their key is kept out of the packet. A batch
whose grader doesn't mark every planted mismatch unsupported is reported as not trusted.

Usage:
    python3 scripts/grade_reasoning.py prepare <run-dir> [--batch-size=4]
        writes results/<snapshot>/reasoning-grades/<run>/attempt-<a>/batch-<k>/packet.md and key.json
        (a new attempt each time; earlier attempts are kept)
    python3 scripts/grade_reasoning.py collect <run-dir>
        after the graders: writes grades.json and grades.md beside key.json (latest attempt)
    python3 scripts/grade_reasoning.py sample <run-dir>
        the members the owner reads for E8 (seeded by the run path, not chosen by hand)
    python3 scripts/grade_reasoning.py agree [<calibration.md>]
        compares the owner's marks in tests/reasoning-grader-calibration.md with the grader's

Nothing in the run folder is edited; output goes to a sibling reasoning-grades/ folder.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from pathlib import Path
from typing import Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

CLAIMS = {"economy_view": "summary", "policy_preference": "reasons"}
VERDICTS = ("supported", "partly", "unsupported", "contradicted")
CONSISTENT = ("supported", "partly")
LINES_PER_ID = 8
MAX_LINE = 900
SECTION_LINES = 12
DECOYS_PER_BATCH = 2
SAMPLE_SIZE = 3
CALIBRATION = snap.REPO_ROOT / "tests" / "reasoning-grader-calibration.md"
WORD = re.compile(r"[a-z0-9.]+")
BRIEFING = "# Economic briefing"
QUOTED = re.compile(r"[\"\u201c']([^\"\u201d']{8,}?)[\"\u201d']")
DATE_PREFIX = re.compile(r"^\d{4}-\d\d-\d\d:\s*")

GRADER_INSTRUCTIONS = """You are grading whether each stated view follows from the evidence cited for it.
Each case gives a member's claim and the evidence lines (verbatim, from what that member was shown)
tagged with the ids the claim cites. Judge each case on its own, only from the evidence shown. Don't
use what you know about the Federal Reserve, these people, or later events. Paraphrase and small
rounding are fine.

- **supported**: the evidence states or directly implies the claim's main point and its specific
  statements (numbers, direction, attributed quotes or rules).
- **partly**: the main point is backed, but at least one specific statement (a number, an attributed
  remark, a stated reason) is not in the evidence or goes beyond it.
- **unsupported**: the evidence does not back the main point, or is about a different person or topic.
- **contradicted**: the evidence says the opposite of the main point.

Output: with one Write call, write `grades.json` in the output folder named in your task:
{"grades": [{"case": "C01", "verdict": "supported", "deciding_line": "<a short excerpt from one
evidence line, or none>", "reason": "<one sentence>"}, ...]} with one entry per case, in order.
Then reply with one line: `done`."""


def grade_root(run_dir: Path) -> Path:
    return run_dir.parent / "reasoning-grades" / run_dir.name


def attempts(run_dir: Path) -> List[Path]:
    root = grade_root(run_dir)
    return sorted(root.glob("attempt-*"), key=lambda p: int(p.name.split("-")[1])) if root.exists() else []


def grade_dir(run_dir: Path) -> Path:
    """The latest grading attempt (earlier attempts are kept beside it)."""
    a = attempts(run_dir)
    if not a:
        raise SystemExit(f"{run_dir} has no grading attempt; run prepare first")
    return a[-1]


def members(run_dir: Path) -> Dict[str, dict]:
    out = {}
    for d in sorted((run_dir / "members").iterdir()):
        p = d / "out" / "prediction.json"
        if p.exists() and (d / "packet.md").exists():
            out[d.name] = {"pred": json.loads(p.read_text()), "packet": (d / "packet.md").read_text()}
    return out


def words(text: str) -> set:
    return set(WORD.findall(text.lower())) - {"the", "a", "of", "and", "to", "in", "is", "that", "for", "on"}


def evidence_for(packet: str, cid: str, claim: str) -> List[str]:
    """Lines of the member's packet tagged with this id (and a short section under a heading tagged
    with it), ranked by word overlap with the claim, at most LINES_PER_ID kept."""
    tag = f"[{cid}]"
    # Only the snapshot part of the packet (briefing and digest), not the member's skill text.
    lines = packet[packet.find(BRIEFING):].splitlines() if BRIEFING in packet else packet.splitlines()
    found: List[str] = []
    for i, line in enumerate(lines):
        if tag not in line:
            continue
        if line.startswith("#"):
            body = []
            for nxt in lines[i + 1:i + 1 + SECTION_LINES]:
                if nxt.startswith("#"):
                    break
                if nxt.strip():
                    body.append(nxt.strip())
            found.append(line.lstrip("# ").strip() + (": " + " / ".join(body) if body else ""))
        else:
            # The digest repeats a quote as "<date>: <quote> [id]" under key stances; keep one copy.
            found.append(DATE_PREFIX.sub("", line.strip().lstrip("- ").strip()).replace(" " + tag, "").replace(tag, "").strip())
    seen, uniq = set(), []
    for f in found:
        if f not in seen:
            seen.add(f)
            uniq.append(f[:MAX_LINE] + ("…" if len(f) > MAX_LINE else ""))
    # A line holding a phrase the claim quotes is always kept (attempt 1 dropped some: #17); the rest
    # are ranked by word overlap with the claim.
    quoted = [q.lower() for q in QUOTED.findall(claim.replace("\u2019", "'")) if len(q.split()) >= 3]
    forced = [k for k, line in enumerate(uniq) if any(q in line.lower().replace("\u2019", "'") for q in quoted)]
    cw = words(claim)
    rest = sorted((k for k in range(len(uniq)) if k not in forced), key=lambda k: (-len(cw & words(uniq[k])), k))
    keep = forced + rest[:max(0, LINES_PER_ID - len(forced))]
    return [uniq[k] for k in sorted(keep)]


def claim_case(name: str, m: dict, kind: str) -> dict:
    block = m["pred"].get(kind) or {}
    text = block.get(CLAIMS[kind], "")
    if kind == "policy_preference":
        text = f"Preferred action: {block.get('action')} {block.get('change_bp')} bp. {text}"
    ev = {c: evidence_for(m["packet"], c, text) for c in block.get("citations", [])}
    return {"member": m["pred"].get("member", name), "surname": name, "kind": kind, "claim": text, "evidence": ev}


def rel(run_dir: Path) -> str:
    try:
        return run_dir.resolve().relative_to(snap.REPO_ROOT).as_posix()
    except ValueError:  # a copy outside the repo (tests)
        return run_dir.resolve().as_posix()


def seed_for(run_dir: Path) -> int:
    return int(hashlib.sha256(rel(run_dir).encode()).hexdigest()[:12], 16)


def decoys(cases: List[dict], rng: random.Random, n: int) -> List[dict]:
    """Claim from one member, evidence from another member's same kind of claim; only pairs whose
    speech citations don't overlap, so the evidence really is someone else's. D49 (#24): the planted
    case keeps only the other member's own speech items; shared econ:/fed: items are dropped, since
    they can genuinely support part of any member's claim."""
    pool = [c for c in cases if c["kind"] == "policy_preference"]
    out, tries = [], 0
    while len(out) < n and tries < 200 and len(pool) > 1:
        tries += 1
        a, b = rng.sample(pool, 2)
        sa = {k for k in a["evidence"] if k.startswith("speech:")}
        sb = {k for k in b["evidence"] if k.startswith("speech:")}
        if not sb or sa & sb or any(d["surname"] == a["surname"] for d in out):
            continue
        own = {k: v for k, v in b["evidence"].items() if k.startswith("speech:")}
        out.append(dict(a, evidence=own, decoy=True, evidence_from=b["surname"]))
    return out


def render_case(cid: str, c: dict) -> str:
    title = "Economy view" if c["kind"] == "economy_view" else "Preferred policy"
    parts = [f"## {cid} · {c['member']} · {title}", "", f"**Claim:** {c['claim']}", "", "**Evidence cited:**"]
    for k, lines in c["evidence"].items():
        if not lines:
            parts.append(f"- [{k}] (no line in the packet carries this id)")
        for line in lines:
            parts.append(f"- [{k}] {line}")
    return "\n".join(parts)


def prepare(run_dir: Path, batch_size: int = 4) -> Path:
    gd = grade_root(run_dir) / f"attempt-{len(attempts(run_dir)) + 1}"
    ms = members(run_dir)
    if not ms:
        raise SystemExit(f"no member outputs under {run_dir}/members")
    rng = random.Random(seed_for(run_dir))
    names = sorted(ms)
    key = {"run": rel(run_dir), "attempt": int(gd.name.split("-")[1]), "lines_per_id": LINES_PER_ID, "batches": []}
    for b, start in enumerate(range(0, len(names), batch_size), 1):
        batch_cases = [claim_case(n, ms[n], k) for n in names[start:start + batch_size] for k in CLAIMS]
        all_cases = batch_cases + decoys([claim_case(n, ms[n], k) for n in names for k in CLAIMS],
                                         rng, DECOYS_PER_BATCH)
        rng.shuffle(all_cases)
        bd = gd / f"batch-{b}"
        (bd / "out").mkdir(parents=True)
        ids = [f"C{i:02d}" for i in range(1, len(all_cases) + 1)]
        body = "\n\n".join(render_case(i, c) for i, c in zip(ids, all_cases))
        (bd / "packet.md").write_text(
            f"# Reasoning grader packet: {key['run']}, batch {b}\n\n{GRADER_INSTRUCTIONS}\n\n"
            f"There are {len(ids)} cases.\n\n{body}\n")
        key["batches"].append({"batch": b, "cases": [
            {"case": i, "member": c["surname"], "kind": c["kind"], "decoy": bool(c.get("decoy")),
             **({"evidence_from": c["evidence_from"]} if c.get("decoy") else {})}
            for i, c in zip(ids, all_cases)]})
    (gd / "key.json").write_text(json.dumps(key, indent=2) + "\n")
    return gd


def collect(run_dir: Path) -> dict:
    gd = grade_dir(run_dir)
    key = json.loads((gd / "key.json").read_text())
    rows, batches = [], []
    for b in key["batches"]:
        got = json.loads((gd / f"batch-{b['batch']}" / "out" / "grades.json").read_text())["grades"]
        by = {g["case"]: g for g in got}
        missing = [c["case"] for c in b["cases"] if c["case"] not in by]
        bad = [g for g in got if g.get("verdict") not in VERDICTS]
        if missing or bad:
            raise SystemExit(f"batch {b['batch']}: missing {missing}, invalid verdicts {[g.get('case') for g in bad]}")
        caught = [by[c["case"]]["verdict"] in ("unsupported", "contradicted") for c in b["cases"] if c["decoy"]]
        batches.append({"batch": b["batch"], "decoys": len(caught), "decoys_caught": sum(caught),
                        "trusted": all(caught)})
        for c in b["cases"]:
            rows.append(dict(c, batch=b["batch"], **{k: by[c["case"]].get(k) for k in ("verdict", "deciding_line", "reason")}))
    real = [r for r in rows if not r["decoy"]]
    per_member: Dict[str, dict] = {}
    for r in real:
        pm = per_member.setdefault(r["member"], {})
        pm[r["kind"]] = r["verdict"]
    for pm in per_member.values():
        pm["consistent"] = all(pm.get(k) in CONSISTENT for k in CLAIMS)
    counts = {k: {v: sum(1 for r in real if r["kind"] == k and r["verdict"] == v) for v in VERDICTS} for k in CLAIMS}
    out = {"run": key["run"], "attempt": key.get("attempt", 1), "batches": batches, "trusted": all(b["trusted"] for b in batches),
           "members": per_member, "counts": counts,
           "members_consistent": sum(pm["consistent"] for pm in per_member.values()),
           "members_total": len(per_member), "cases": rows}
    (gd / "grades.json").write_text(json.dumps(out, indent=2) + "\n")
    (gd / "grades.md").write_text(render(out))
    return out


def render(g: dict) -> str:
    dc = sum(b["decoys_caught"] for b in g["batches"])
    dn = sum(b["decoys"] for b in g["batches"])
    lines = [f"# Reasoning grades (model grader, E8): `{g['run']}`, attempt {g.get('attempt', 1)}", "",
             f"Planted mismatches caught: **{dc}/{dn}** ({'trusted' if g['trusted'] else 'NOT trusted: a batch missed a planted mismatch'}).",
             f"Members whose economy view and preferred policy both follow from their citations "
             f"(supported or partly): **{g['members_consistent']}/{g['members_total']}**.", "",
             "| Member | Economy view | Preferred policy | Consistent |", "| --- | --- | --- | --- |"]
    for m, pm in sorted(g["members"].items()):
        lines.append(f"| {m} | {pm.get('economy_view')} | {pm.get('policy_preference')} | {'yes' if pm['consistent'] else 'no'} |")
    lines += ["", "## Every case (including the planted mismatches)", "",
              "| Batch | Case | Member | Claim | Planted? | Verdict | Reason |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in sorted(g["cases"], key=lambda r: (r["batch"], r["case"])):
        planted = f"yes (evidence from {r['evidence_from']})" if r["decoy"] else ""
        reason = (r.get("reason") or "").replace("|", "/")
        lines.append(f"| {r['batch']} | {r['case']} | {r['member']} | {r['kind']} | {planted} | {r['verdict']} | {reason} |")
    lines += ["", "Grader: fresh-context subagents per `.claude/skills/reasoning-grader/SKILL.md`, reading only "
              "the batch packet. The person check (E8) and the agreement with it are in "
              "`tests/reasoning-grader-calibration.md`.", ""]
    return "\n".join(lines)


def sample(run_dir: Path) -> List[str]:
    rng = random.Random(seed_for(run_dir) ^ 0x5EED)
    return sorted(rng.sample(sorted(members(run_dir)), SAMPLE_SIZE))


ROW = re.compile(r"^\|\s*(results/[^|]+?)\s*\|\s*([a-z]+)\s*\|\s*(yes|no|)\s*\|")


def agree(path: Path = CALIBRATION) -> dict:
    """Owner marks (yes/no per sampled member) against the grader's consistent flag."""
    pairs = []
    for line in path.read_text().splitlines():
        m = ROW.match(line.strip())
        if not m or not m.group(3):
            continue
        run, member, owner = m.group(1), m.group(2), m.group(3) == "yes"
        a = attempts(snap.REPO_ROOT / run)
        gf = a[-1] / "grades.json" if a else None
        if not gf or not gf.exists():
            continue
        model = json.loads(gf.read_text())["members"].get(member, {}).get("consistent")
        if model is not None:
            pairs.append({"run": run, "member": member, "owner": owner, "model": model})
    n = len(pairs)
    return {"pairs": pairs, "n": n, "agree": sum(p["owner"] == p["model"] for p in pairs),
            "rate": round(sum(p["owner"] == p["model"] for p in pairs) / n, 2) if n else None}


def main(argv: List[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    flags = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    if not args:
        print(__doc__)
        return 2
    cmd = args[0]
    if cmd == "prepare":
        gd = prepare(Path(args[1]).resolve(), int(flags.get("batch-size", 4)))
        for p in sorted(gd.glob("batch-*/packet.md")):
            print(rel(p))
    elif cmd == "collect":
        g = collect(Path(args[1]).resolve())
        print(render(g).split("\n\n| Member")[0])
    elif cmd == "sample":
        print(" ".join(sample(Path(args[1]).resolve())))
    elif cmd == "agree":
        a = agree(Path(args[1]) if len(args) > 1 else CALIBRATION)
        print(json.dumps(a, indent=2))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
