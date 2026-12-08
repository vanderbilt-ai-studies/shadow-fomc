#!/usr/bin/env python3
"""Where a meeting is in the run-the-next-meeting checklist, and what to type next.

Reads only files already in the repo (snapshots, digests, market pricing, results, git status);
it never collects, runs or changes anything.

Usage:
    python3 scripts/next_meeting.py setup                 # is this computer ready? (Python, Mac, FRED key, git)
    python3 scripts/next_meeting.py status                # every registered meeting, one line each
    python3 scripts/next_meeting.py status <snapshot>     # the full checklist for one, with the next command
        [--runs N]                                        # runs wanted (default: 2 for -early, 3 for -final, else 1)

The guided version of the whole process is the Claude Code skill `.claude/skills/next-meeting/SKILL.md`.
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402
import secrets_env  # noqa: E402

REPO_ROOT = snap.REPO_ROOT
FED_TYPES = {"statement", "minutes", "vote_record", "roster"}
SPEECH_TYPES = {"speech", "press_conference", "testimony"}


@dataclass
class Step:
    n: int
    title: str
    done: Optional[bool]          # None = can't be checked by code (you check it)
    detail: str = ""
    command: str = ""
    when: str = ""                # earliest time it can be done, if it matters
    who: str = "you"              # "you" or "Claude Code"
    notes: List[str] = field(default_factory=list)


def default_runs(name: str) -> int:
    return 2 if name.endswith("-early") else 3 if name.endswith("-final") else 1


def _manifest_items(sdir: Path) -> List[dict]:
    p = sdir / snap.MANIFEST
    return json.loads(p.read_text()).get("items", []) if p.exists() else []


def _econ_provisional(sdir: Path, items: List[dict]) -> bool:
    for it in items:
        if it.get("type") != "economic_data":
            continue
        f = sdir / it.get("path", "")
        try:
            if json.loads(f.read_text()).get("provisional"):
                return True
        except (OSError, ValueError):
            return True
    return False


def _market_rows(decision_day: str, repo_root: Path) -> List[List[str]]:
    import csv
    p = repo_root / "data" / "market-pricing.csv"
    if not p.exists():
        return []
    with p.open(newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("meeting") == decision_day]


def _git(args: List[str], repo_root: Path) -> Optional[str]:
    try:
        r = subprocess.run(["git", *args], cwd=repo_root, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def _published(results: Path, repo_root: Path) -> Optional[bool]:
    """True when the results folder has no uncommitted changes and no unpushed commits."""
    rel = results.relative_to(repo_root).as_posix()
    dirty = _git(["status", "--porcelain", "--", rel], repo_root)
    ahead = _git(["rev-list", "--count", "@{u}..HEAD", "--", rel], repo_root)
    if dirty is None or ahead is None:
        return None
    return dirty.strip() == "" and ahead.strip() in ("", "0")


def steps(name: str, meetings: Dict[str, dict], runs_wanted: Optional[int] = None,
          repo_root: Path = REPO_ROOT, now: Optional[datetime] = None) -> List[Step]:
    """The checklist for one snapshot, in order. Reads files only."""
    now = now or datetime.now(snap.ET)
    m = meetings.get(name)
    if m is None:
        base = name.split("-early")[0].split("-final")[0]
        end = base if len(base) == 10 and base[4] == base[7] == "-" else "<decision day>"
        return [Step(1, "Register the meeting", False,
                     f"{name!r} isn't registered yet (a meeting's inputs live in a snapshot folder named after its decision day). Check the dates and whether it has a dot plot "
                     "(marked * on federalreserve.gov/monetarypolicy/fomccalendars.htm).",
                     f"python3 scripts/snapshot.py add-meeting --start <first day> --end {end} [--sep]"
                     " [--variant early --data-cutoff blackout]")]
    cut = snap.compute_cutoffs(m)
    decision_day = m["meeting_end"]
    as_of = (cut.data - timedelta(days=1)).date()
    sdir = repo_root / "data" / "snapshots" / name
    items = _manifest_items(sdir)
    types = {it.get("type") for it in items}
    res = repo_root / "results" / name
    runs_wanted = runs_wanted or default_runs(name)
    runs = sorted(p.parent for p in res.glob("run-*/run.json"))
    frozen = (sdir / snap.FROZEN).exists()
    decided = now >= datetime.combine(date.fromisoformat(decision_day), datetime.min.time(), tzinfo=snap.ET) + timedelta(hours=14)
    out = [
        Step(1, "Register the meeting", True, f"meeting {m['meeting_start']} to {decision_day}"
             + ("; dot plot meeting" if m.get("sep") else "")),
        Step(2, "Create the snapshot folder", (sdir / snap.MANIFEST).exists(), "",
             f"python3 scripts/snapshot.py init {name}"),
        Step(3, "Collect Fed records (statement, minutes, votes, roster)", FED_TYPES <= types,
             "then skim tests/verification-report.md for FAILED or NEEDS YOU",
             f"python3 scripts/collect_fed_records.py {name}"),
        Step(4, "Collect speeches and testimony", bool(types & SPEECH_TYPES),
             "needs a Mac; then set any 'topic unclear' calls in data/topic-calls.json and rerun",
             f"python3 scripts/collect_speeches.py {name} --refresh",
             when=f"after the blackout starts ({cut.fed_communication.date().isoformat()})"),
        Step(5, "Refresh member profiles if a voter is new or has shifted", None,
             "compare this snapshot's roster with the last meeting's; a new voter needs a profile, and a new Reserve Bank president an entry in data/member-sources.json",
             "edit profiles/<member>.md and bump its profile_version"),
        Step(6, "Collect economic data", "economic_data" in types and not _econ_provisional(sdir, items),
             "needs your FRED key in .env" + ("; collected early, so marked provisional: rerun"
                                               if "economic_data" in types and _econ_provisional(sdir, items) else ""),
             f"python3 scripts/collect_econ_data.py {name}", when=f"on or after {as_of.isoformat()}"),
        Step(7, "Build the evidence digests", (repo_root / "data" / "digests" / name / "briefing.md").exists(),
             "rebuild after any new data", f"python3 scripts/build_digests.py {name}"),
        Step(8, "Record market odds (CME FedWatch or WIRP) by hand", bool(_market_rows(decision_day, repo_root)),
             "one row per outcome in data/market-pricing.csv, from a dated source",
             "python3 scripts/market_pricing.py validate"),
        Step(9, "Check and freeze the snapshot", frozen, "after freezing, its inputs can't change",
             f"python3 scripts/snapshot.py validate {name} && python3 scripts/snapshot.py freeze {name}"),
        Step(10, f"Run the committee ({runs_wanted} run{'s' if runs_wanted != 1 else ''})", len(runs) >= runs_wanted,
             f"{len(runs)} of {runs_wanted} done; about 900k tokens each",
             f"in Claude Code: \"run the committee for {name}\" (skill: meeting-runner)", who="Claude Code"),
    ]
    if runs_wanted > 1:
        out.append(Step(11, "Combine the runs into the official prediction", (res / "pooled-d35.json").exists(), "",
                        f"python3 scripts/pool_runs.py {name} "
                        + " ".join(f"results/{name}/run-{i}/chair/runs.json" for i in range(1, runs_wanted + 1))
                        + f" --md results/{name}/pooled-d35.md --json results/{name}/pooled-d35.json"))
    pub = _published(res, repo_root) if res.exists() and runs else False
    out.append(Step(12, "Commit and push before the decision", pub,
                    f"deadline: 2 p.m. ET on {decision_day}" + ("" if pub is not None else "; couldn't read git status"),
                    f"git status   # then commit results/{name} and push"))
    scored = bool(runs) and all((r / "score.md").exists() for r in runs)
    out.append(Step(13, "Score against what happened", scored,
                    "needs a later snapshot with this meeting's vote record and statement",
                    " && ".join(f"python3 scripts/score_committee.py {name} {r.relative_to(repo_root).as_posix()}"
                                f" --md {r.relative_to(repo_root).as_posix()}/score.md" for r in runs)
                    or f"python3 scripts/score_committee.py {name} results/{name}/run-1 --md results/{name}/run-1/score.md",
                    when=f"after 2 p.m. ET on {decision_day}"))
    data_js = repo_root / "artifact" / "data.js"
    out.append(Step(14, "Rebuild the page data", data_js.exists() and name in data_js.read_text(errors="ignore"),
                    "then preview: python3 -m http.server 8765 --directory artifact",
                    "python3 scripts/build_artifact_data.py"))
    for s in out:
        if s.when and s.done is False and s.n in (4, 6) and _too_early(s.n, now, cut, as_of):
            s.notes.append("not yet: " + s.when)
        if s.n == 13 and s.done is False and not decided:
            s.notes.append("not yet: " + s.when)
    return out


def _too_early(n: int, now: datetime, cut, as_of: date) -> bool:
    if n == 4:
        return now < cut.fed_communication
    return now.date() < as_of


def next_step(ss: List[Step]) -> Optional[Step]:
    for s in ss:
        if s.done is False:
            return s
    return None


def render(name: str, ss: List[Step]) -> str:
    mark = {True: "[x]", False: "[ ]", None: "[?]"}
    lines = [f"Checklist for {name}", ""]
    for s in ss:
        extra = [x for x in (s.detail, *s.notes) if x]
        lines.append(f"{mark[s.done]} {s.n:>2}. {s.title}" + (f"  ({'; '.join(extra)})" if extra else ""))
    nx = next_step(ss)
    lines.append("")
    if nx is None:
        lines.append("All checkable steps are done. [?] steps are for you to confirm.")
    else:
        lines.append(f"Next: step {nx.n}, {nx.title}" + (f" ({nx.notes[0]})" if nx.notes else ""))
        lines.append(f"  {nx.command}")
    lines.append("")
    lines.append("[x] done  [ ] to do  [?] check yourself")
    return "\n".join(lines)


def summary_line(name: str, ss: List[Step]) -> str:
    nx = next_step(ss)
    done = sum(1 for s in ss if s.done)
    return f"{name:<20} {done}/{len(ss)} steps done; next: " + (f"{nx.n}. {nx.title}" if nx else "nothing")


@dataclass
class Check:
    name: str
    ok: bool
    note: str
    needed_for: str


def setup_checks(env: Optional[dict] = None, dotenv: Optional[Path] = None) -> List[Check]:
    """Is this computer ready? Never prints or returns a key's value."""
    env = os.environ if env is None else env
    out = [Check("Python 3.9 or newer", sys.version_info >= (3, 9), platform.python_version(), "everything")]
    mac = platform.system() == "Darwin"
    out.append(Check("macOS with Swift (reads press-conference PDFs)", mac and shutil.which("swift") is not None,
                     "found" if mac and shutil.which("swift") else ("not a Mac" if not mac else "install Xcode command line tools: xcode-select --install"),
                     "step 4, speeches"))
    key = env.get("FRED_API_KEY") or secrets_env.read_dotenv(dotenv or REPO_ROOT / ".env").get("FRED_API_KEY")
    out.append(Check("FRED API key", bool(key),
                     "found (value not shown)" if key else "free at fred.stlouisfed.org/docs/api/api_key.html; put FRED_API_KEY=... in .env in the repo folder",
                     "step 6, economic data"))
    out.append(Check("git", shutil.which("git") is not None, "found" if shutil.which("git") else "install git", "saving and publishing results"))
    out.append(Check("Claude Code", shutil.which("claude") is not None,
                     "found" if shutil.which("claude") else "not on PATH; the Claude desktop app's Code tab also works",
                     "step 10, the committee runs"))
    return out


def render_setup(cs: List[Check]) -> str:
    lines = ["Setup check", ""]
    for c in cs:
        lines.append(f"{'[x]' if c.ok else '[ ]'} {c.name}: {c.note}  (needed for {c.needed_for})")
    lines.append("")
    lines.append("Ready." if all(c.ok for c in cs) else "Fix the [ ] items above before the steps that need them.")
    return "\n".join(lines)


def main(argv: List[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "setup":
        cs = setup_checks()
        print(render_setup(cs))
        return 0 if all(c.ok for c in cs) else 1
    if argv[0] == "status":
        meetings = snap.load_meetings()
        rest = argv[1:]
        runs = None
        if "--runs" in rest:
            i = rest.index("--runs")
            runs = int(rest[i + 1])
            rest = rest[:i] + rest[i + 2:]
        if not rest:
            for name in meetings:
                print(summary_line(name, steps(name, meetings, default_runs(name))))
            return 0
        print(render(rest[0], steps(rest[0], meetings, runs)))
        return 0
    print(f"unknown command {argv[0]!r}; try: setup, status", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
