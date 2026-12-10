"""Write results/INDEX.md: for every run, its inputs, the code commit it ran on, and its raw output (#30).

The facts come from each run's own run.json (and git, for the commit that added the run), so the index
can't drift from the runs; tests/test_results_index.py fails if the committed index is out of date.
Run files themselves are never edited (tests/results-lock.json).

    python3 scripts/results_index.py            # rewrite results/INDEX.md
    python3 scripts/results_index.py --check    # exit 1 if it is out of date
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
OUT = RESULTS / "INDEX.md"

# Result folders that are not committee runs (glob patterns under results/), and where each is explained.
OTHER = [
    ("pilot/", "single-member pilot calls on past meetings (AC4)", "tests/member-pilot.md"),
    ("chair/", "Chair-rule checks on past meetings", "tests/chair-and-statement-results.md"),
    ("statement/", "statement-writer checks on past meetings", "tests/chair-and-statement-results.md"),
    ("memorization-probe/", "does the model already know a past outcome?", "results/memorization-probe/README.md"),
    ("*/reasoning-grades/", "E8 model-grader attempts (all kept)", "tests/reasoning-grader-calibration.md"),
    ("*/assembly-test/", "first end-to-end assembly of the pipeline; not a scored run", "tests/chair-and-statement-results.md"),
    ("*/retest-*/", "labeled after-the-fact retest (#32: Warsh only, member rule 7); each call has packet.md, out/, retest.json", "tests/e8-retest-32.md"),
    ("*/plain-baseline/attempt-*/", "plain-model baseline attempt 1, truncated and kept, not counted (#26)", "docs/WRITEUP.md"),
]


def added_by(path):
    """Short hash and date of the commit that first added `path`."""
    out = subprocess.run(
        ["git", "log", "--diff-filter=A", "--format=%h %ad", "--date=format:%Y-%m-%d %H:%M %z", "--", str(path)],
        cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip().splitlines()
    return out[-1] if out else "not committed yet"


def rel(p):
    return p.relative_to(ROOT).as_posix()


def link(p, text=None):
    r = rel(p)
    return f"[{text or r}]({Path(r).relative_to('results').as_posix() if r.startswith('results/') else '../' + r})"


def frozen_hash(snapshot):
    f = ROOT / "data" / "snapshots" / snapshot / "FROZEN.json"
    return json.loads(f.read_text())["sha256"] if f.exists() else None


def hash_line(run):
    h = run.get("snapshot_hash", "")
    fh = frozen_hash(run["snapshot"])
    if h.startswith("UNFROZEN:"):  # runner.py records the content hash of a snapshot not yet frozen
        h = h[len("UNFROZEN:"):]
        same = "; frozen later with the same hash" if fh == h else "; frozen later with a **different** hash" if fh else ""
        return f"`{h[:12]}…` (not frozen when run{same})"
    match = " (matches the frozen hash)" if fh and fh == h else " (**does not match** the frozen hash)" if fh else ""
    return f"`{h[:12]}…`{match}"


def committee_entry(d):
    run = json.loads((d / "run.json").read_text())
    snap = run["snapshot"]
    lines = [f"### {rel(d)}", ""]
    lines.append(f"- **Kind:** {run.get('kind')}; **snapshot:** `{snap}`, hash {hash_line(run)}")
    lines.append(f"- **Code commit it ran on:** `{run.get('code_version')}`; **added to the repo by:** `{added_by(d / 'run.json')}`")
    model = run.get("model") or "not recorded in this run.json (members ran on Claude Opus 5.5; README, AI use)"
    lines.append(f"- **Model:** {model}")
    inputs = [f"snapshot manifest `data/snapshots/{snap}/manifest.json`"]
    if (d / "members").is_dir():
        inputs.append(f"each member's evidence packet `members/*/packet.md` ({len(list((d / 'members').glob('*/packet.md')))} members)")
    if run.get("profile_versions"):
        inputs.append("member profiles `profiles/` at the versions in run.json")
    if (d / "statement" / "packet.md").exists():
        inputs.append("statement-writer packet `statement/packet.md`")
    if (d / "packet.md").exists():
        inputs.append("one packet `packet.md`")
    lines.append("- **Inputs:** " + "; ".join(inputs))
    raw = [n for n in ("members/*/out/", "members/*/second/out/", "chair/out/", "statement/out/", "transcript.md",
                       "prediction.json", "statement.md")
           if (list(d.glob(n.rstrip('/'))) if '*' in n else (d / n.rstrip('/')).exists())]
    lines.append("- **Raw output:** " + ", ".join(f"`{n}`" for n in raw))
    scored = [link(d / f) for f in ("score.md", "score.json") if (d / f).exists()]
    lines.append("- **Score:** " + (", ".join(scored) if scored else "not scored yet"))
    if (d / "tokens.json").exists():
        tok = json.loads((d / "tokens.json").read_text()).get("total")
        lines.append(f"- **Tokens:** {tok:,}" if tok else f"- **Tokens:** {link(d / 'tokens.json')}")
    elif run.get("tokens"):
        lines.append(f"- **Tokens:** {run['tokens']:,} ({run.get('calls', '?')} call)")
    lines.append(f"- **Full record:** {link(d / 'run.json')}")
    return lines


def build():
    out = ["# Results index", "",
           "*Generated by `python3 scripts/results_index.py` from each run's `run.json` (#30); do not edit by hand. "
           "For every run: the snapshot it read and that snapshot's hash, the code commit it ran on, the commit that "
           "added it, its inputs, its raw output and its score. Paths are inside the run's folder unless they start "
           "with `data/` or `profiles/`.*", ""]
    for meeting in sorted(p for p in RESULTS.iterdir() if p.is_dir() and p.name[:4].isdigit()):
        out += [f"## {meeting.name}", ""]
        for pooled in ("pooled-d35.md", "december-report.md"):
            if (meeting / pooled).exists():
                out.append(f"- **{'Combined prediction (D35)' if pooled.startswith('pooled') else 'December report'}:** "
                           f"{link(meeting / pooled)}, added by `{added_by(meeting / pooled)}`")
        out.append("")
        runs = sorted(meeting.glob("run-*")) + sorted(p for p in meeting.glob("plain-baseline*") if (p / "run.json").exists())
        for d in runs:
            out += committee_entry(d) + [""]
    out += ["## Other result folders", "", "| Folder | What it is | Explained in |", "| --- | --- | --- |"]
    for pattern, what, doc in OTHER:
        for found in sorted(RESULTS.glob(pattern.rstrip("/"))):
            folder = found.relative_to(RESULTS).as_posix() + "/"
            out.append(f"| `results/{folder}` | {what} | [{doc}]({'../' + doc if not doc.startswith('results/') else doc[len('results/'):]}) |")
    return "\n".join(out) + "\n"


def main(argv):
    text = build()
    if "--check" in argv:
        current = OUT.read_text() if OUT.exists() else ""
        if current != text:
            print("results/INDEX.md is out of date: run python3 scripts/results_index.py")
            return 1
        print("results/INDEX.md is current")
        return 0
    OUT.write_text(text)
    print(f"wrote {rel(OUT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
