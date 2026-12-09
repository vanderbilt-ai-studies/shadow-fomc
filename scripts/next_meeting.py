#!/usr/bin/env python3
"""Where a meeting is in the run-the-next-meeting checklist, and what to type next.

Reads only files already in the repo (snapshots, digests, market pricing, results, git status);
it never collects, runs or changes anything.

Usage:
    python3 scripts/next_meeting.py setup                 # is this computer ready? (Python, Mac, FRED key, git)
    python3 scripts/next_meeting.py next                  # the next Fed meeting and its key dates
    python3 scripts/next_meeting.py check-sources         # do the Fed, bank and FRED sources still respond as expected?
    python3 scripts/next_meeting.py lock-results          # after committing new runs: add them to the past-results lock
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


def _surname(full: str) -> str:
    parts = [w for w in full.replace(",", " ").split() if w.lower().strip(".") not in ("jr", "sr", "ii", "iii")]
    return parts[-1].lower() if parts else ""


def _supported_sources() -> Optional[set]:
    try:
        import collect_speeches  # noqa: E402
        return set(collect_speeches.ADAPTERS)
    except Exception:
        return None


def roster_check(sdir: Path, items: List[dict], decision_day: str, repo_root: Path = REPO_ROOT) -> Dict[str, object]:
    """Who votes per this snapshot's roster, and what each new voter still needs: a profile and, for a Reserve
    Bank president, a speech source the collector supports. Also flags a likely January rotation."""
    roster_item = next((it for it in items if it.get("type") == "roster"), None)
    if roster_item is None:
        return {"found": False}
    try:
        roster = json.loads((sdir / roster_item["path"]).read_text())
    except (OSError, ValueError, KeyError):
        return {"found": False}
    voters = roster.get("voters", [])
    profiles = {f.stem for f in (repo_root / "profiles").glob("*.md") if not f.name.startswith("_")}
    try:
        presidents = json.loads((repo_root / "data" / "member-sources.json").read_text()).get("presidents", {})
    except (OSError, ValueError):
        presidents = {}
    supported = _supported_sources()
    no_profile = [v for v in voters if _surname(v) not in profiles]
    no_source = [v for v in voters if v in presidents and supported is not None
                 and presidents[v].get("source") not in supported]
    src = str(roster.get("source", ""))
    years = [w[:4] for w in src.replace(",", " ").split() if len(w) >= 4 and w[:4].isdigit()]
    rotation = bool(years) and years[-1] != decision_day[:4]
    return {"found": True, "voters": voters, "no_profile": no_profile, "no_source": no_source,
            "rotation": rotation, "source": src}


def later_outcome_snapshot(decision_day: str, name: str, repo_root: Path = REPO_ROOT) -> Optional[str]:
    """A later snapshot holding this meeting's vote record (scores come only from later snapshots)."""
    want = f"fed:vote-record-{decision_day}"
    for d in sorted((repo_root / "data" / "snapshots").glob("*/")):
        if d.name == name or d.name <= decision_day:
            continue
        if any(it.get("id") == want for it in _manifest_items(d)):
            return d.name
    return None


def _member_step(sdir: Path, items: List[dict], decision_day: str, repo_root: Path, name: str) -> Step:
    rc = roster_check(sdir, items, decision_day, repo_root)
    cmd = f"see docs/NEW-MEMBER.md; then python3 scripts/build_member_skills.py --check-only"
    if not rc.get("found"):
        return Step(5, "Every voter has a member profile", None, "needs the roster from step 3", cmd)
    gaps = []
    if rc["no_profile"]:
        gaps.append("no profile yet: " + ", ".join(rc["no_profile"]))
    if rc["no_source"]:
        gaps.append("speech source not supported by the collector: " + ", ".join(rc["no_source"]))
    notes = []
    if rc["rotation"]:
        notes.append(f"the roster comes from {rc['source']}, but four Reserve Bank voting seats rotate every January: "
                     "check this year's voters on federalreserve.gov/monetarypolicy/fomc.htm")
    if gaps:
        return Step(5, "Every voter has a member profile", False, "; ".join(gaps), cmd, notes=notes)
    return Step(5, "Every voter has a member profile", None if rc["rotation"] else True,
                "all voters have profiles; refresh any whose views have shifted (bump profile_version)", cmd, notes=notes)


def plain_baseline_required(name: str, m: dict, repo_root: Path = REPO_ROOT) -> bool:
    """D50: official predictions from data/plain-baseline.json's first meeting on get a plain-model baseline."""
    try:
        start = json.loads((repo_root / "data" / "plain-baseline.json").read_text())["from_meeting"]
    except (OSError, ValueError, KeyError):
        return False
    return m.get("data_cutoff") != "blackout" and m["meeting_end"] >= start


def _plain_done(res: Path) -> bool:
    f = res / "plain-baseline" / "run.json"
    try:
        return json.loads(f.read_text()).get("check") == "pass"
    except (OSError, ValueError):
        return False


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
    needs_plain = plain_baseline_required(name, m, repo_root)
    plain_ok = _plain_done(res)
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
        _member_step(sdir, items, decision_day, repo_root, name),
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
        Step(10, f"Run the committee ({runs_wanted} run{'s' if runs_wanted != 1 else ''})"
             + (" and the plain-model baseline" if needs_plain else ""),
             len(runs) >= runs_wanted and (plain_ok if needs_plain else True),
             f"{len(runs)} of {runs_wanted} done; about 900k tokens each"
             + (f"; plain-model baseline (D50, one call, ~110k tokens): {'done' if plain_ok else 'not yet'}" if needs_plain else ""),
             f"in Claude Code: \"run the committee for {name}\" (skill: meeting-runner)"
             + (f"; baseline: python3 scripts/plain_baseline.py prepare {name}, one subagent call, then record" if needs_plain and not plain_ok else ""),
             who="Claude Code"),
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
                    (f"actual outcome is in snapshot {later_outcome_snapshot(decision_day, name, repo_root)}"
                     if later_outcome_snapshot(decision_day, name, repo_root) else
                     "needs a later snapshot with this meeting's vote record: register the next meeting and collect its Fed records (steps 1-3)"),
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


CALENDAR_FILE = REPO_ROOT / "data" / "fomc-calendar.json"


def upcoming(now: Optional[datetime] = None, path: Path = CALENDAR_FILE) -> Optional[dict]:
    """The next meeting with a policy decision whose decision (2 p.m. ET) hasn't happened yet."""
    now = now or datetime.now(snap.ET)
    cal = json.loads(path.read_text())
    for m in sorted(cal["meetings"], key=lambda x: x["end"]):
        decision = datetime.combine(date.fromisoformat(m["end"]), datetime.min.time(), tzinfo=snap.ET) + timedelta(hours=14)
        if m.get("policy_decision", True) and decision > now:
            return dict(m, checked=cal.get("source_checked", "?"))
    return None


def render_next(m: Optional[dict], meetings: Dict[str, dict]) -> str:
    if m is None:
        return ("No upcoming meeting in data/fomc-calendar.json. Add the next year's dates from "
                "federalreserve.gov/monetarypolicy/fomccalendars.htm.")
    start = date.fromisoformat(m["start"])
    blackout = snap.blackout_start(start).date()
    registered = [n for n in meetings if meetings[n]["meeting_end"] == m["end"]]
    sep = {True: "yes", False: "no", None: "not marked yet on the Fed calendar (check for an *)"}[m.get("sep")]
    lines = [f"Next meeting: {m['start']} to {m['end']} (decision at 2 p.m. ET on {m['end']}; dates tentative, calendar checked {m['checked']})",
             f"  Dot plot meeting: {sep}",
             f"  Blackout starts (collect speeches after): {blackout.isoformat()}",
             f"  Economic data and market odds (collect on or after): {(start - timedelta(days=1)).isoformat()}",
             f"  Commit the prediction before: 2 p.m. ET on {m['end']}"]
    if start.month == 1:
        lines.append("  January: four Reserve Bank voting seats rotate; new voters need profiles (docs/NEW-MEMBER.md).")
    lines.append("")
    if registered:
        lines.append(f"Registered as: {', '.join(registered)}. Next: python3 scripts/next_meeting.py status {registered[0]}")
    else:
        lines.append("Not registered yet. Run (add --sep if it is a dot plot meeting):")
        lines.append(f"  python3 scripts/snapshot.py add-meeting --start {m['start']} --end {m['end']}")
    lines.append("A week before the blackout, check the data sources: python3 scripts/next_meeting.py check-sources")
    return "\n".join(lines)


BANK_PAGES = {"ny": "https://www.newyorkfed.org/newsevents/speeches/index",
              "cle": "https://www.clevelandfed.org/sitemap.xml",
              "mpls": "https://www.minneapolisfed.org",
              "dal": "https://www.dallasfed.org/news/speeches/",
              "phl": "https://www.philadelphiafed.org"}


def source_list(repo_root: Path = REPO_ROOT) -> List[tuple]:
    """(name, url, text the page must contain). The FRED key is added at fetch time, never stored or shown."""
    out = [("Fed meeting calendar", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm", "fomcminutes"),
           ("Fed Board speeches feed", "https://www.federalreserve.gov/json/ne-speeches.json", '"d"'),
           ("Fed Board testimony feed", "https://www.federalreserve.gov/json/ne-testimony.json", '"d"'),
           ("FRED data service", "https://api.stlouisfed.org/fred/series?series_id=UNRATE&file_type=json", "seriess")]
    try:
        presidents = json.loads((repo_root / "data" / "member-sources.json").read_text()).get("presidents", {})
    except (OSError, ValueError):
        presidents = {}
    for who, cfg in presidents.items():
        url = BANK_PAGES.get(cfg.get("source", ""))
        out.append((f"speeches for {who}", url, "") if url else (f"speeches for {who}", None, ""))
    return out


def _fetch(url: str, timeout: int = 20) -> tuple:
    import urllib.request
    import urllib.error
    if "api.stlouisfed.org" in url:
        key = os.environ.get("FRED_API_KEY") or secrets_env.read_dotenv(REPO_ROOT / ".env").get("FRED_API_KEY")
        if not key:
            return 0, "no FRED key"
        url = url + "&api_key=" + key
    req = urllib.request.Request(url, headers={"User-Agent": "shadow-fomc-collector/0.1 (research project; public pages only)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(400_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # network down, DNS, timeout
        return 0, type(e).__name__


def check_sources(fetch=_fetch, repo_root: Path = REPO_ROOT) -> List[dict]:
    res = []
    for name, url, must in source_list(repo_root):
        if url is None:
            res.append({"name": name, "ok": False, "note": "no collector for this bank: add one to scripts/collect_speeches.py"})
            continue
        status, body = fetch(url)
        ok = status == 200 and (must in body if must else True)
        note = "ok" if ok else (f"HTTP {status}" if status else f"no response ({body})")
        if status == 200 and must and must not in body:
            note = "page loaded but looks different (expected content missing): the collector may need updating"
        res.append({"name": name, "ok": ok, "note": note, "url": url.split("?")[0]})
    return res


LOCK_FILE = REPO_ROOT / "tests" / "results-lock.json"
LOCK_GLOBS = ["run-*/members/*/out/*", "run-*/members/*/second/out/*", "run-*/statement/out/*", "run-*/chair/out/*",
              "run-*/prediction.json", "run-*/transcript.md", "run-*/statement.md", "run-*/statement.diff",
              "run-*/run.json", "run-*/tokens.json", "run-*/snapshot-hash.txt",
              "plain-baseline/packet.md", "plain-baseline/prediction.json", "plain-baseline/statement.md",
              "plain-baseline/run.json", "plain-baseline/snapshot-hash.txt", "plain-baseline/attempt-*/*"]


def results_files(repo_root: Path = REPO_ROOT) -> Dict[str, str]:
    """sha256 of every committed run output (not scores or pooled summaries, which are added after a decision)."""
    import hashlib
    out = {}
    for meeting in sorted((repo_root / "results").glob("*/")):
        for g in LOCK_GLOBS:
            for f in sorted(meeting.glob(g)):
                if f.is_file():
                    out[f.relative_to(repo_root).as_posix()] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


def lock_check(repo_root: Path = REPO_ROOT, lock: Path = LOCK_FILE) -> Dict[str, List[str]]:
    locked = json.loads(lock.read_text())["files"] if lock.exists() else {}
    now = results_files(repo_root)
    return {"changed": [p for p, h in locked.items() if p in now and now[p] != h],
            "missing": [p for p in locked if p not in now],
            "new": [p for p in now if p not in locked]}


def lock_add_new(repo_root: Path = REPO_ROOT, lock: Path = LOCK_FILE) -> int:
    """Add run outputs not yet locked. Never changes or removes an existing entry."""
    data = json.loads(lock.read_text()) if lock.exists() else {
        "_note": "sha256 of every committed run output. Entries are only ever added (python3 scripts/next_meeting.py "
                 "lock-results); tests/test_past_results.py fails if a locked file changes or disappears.", "files": {}}
    now = results_files(repo_root)
    new = {p: h for p, h in now.items() if p not in data["files"]}
    data["files"].update(new)
    data["files"] = dict(sorted(data["files"].items()))
    lock.write_text(json.dumps(data, indent=1) + "\n")
    return len(new)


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
    if argv[0] == "next":
        print(render_next(upcoming(), snap.load_meetings()))
        return 0
    if argv[0] == "check-sources":
        res = check_sources()
        for r in res:
            print(f"{'[x]' if r['ok'] else '[ ]'} {r['name']}: {r['note']}" + (f"  ({r['url']})" if r.get("url") else ""))
        bad = [r for r in res if not r["ok"]]
        print("" if not bad else "\nA failing source gets an issue (with this output) before any fix.")
        return 1 if bad else 0
    if argv[0] == "lock-results":
        chk = lock_check()
        if chk["changed"] or chk["missing"]:
            print("Locked run outputs changed or missing (not adding anything):")
            for p in chk["changed"] + chk["missing"]:
                print("  " + p)
            return 1
        print(f"added {lock_add_new()} new run output(s) to tests/results-lock.json")
        return 0
    print(f"unknown command {argv[0]!r}; try: setup, next, status, check-sources, lock-results", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
