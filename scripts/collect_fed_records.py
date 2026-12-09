#!/usr/bin/env python3
"""Collect official Fed records into a snapshot (issue #2).

For a snapshot (any meeting registered in data/meetings.json) this adds:
  - the previous meeting's statement (word for word) and implementation note
  - the previous meeting's minutes, if released before the data cutoff
  - the latest Summary of Economic Projections (medians, ranges, full dot distribution)
  - a vote record for every meeting in the 12 months before this one (decision, vote,
    dissenters, what each preferred, and the direction of each dissent)
  - the roster: who votes, the Chair, alternates, and non-voting participants, with notes
    on anything that needs a manual check
Then it writes a spot-check list for the snapshot in tests/spot-checks.md.

Usage:
    python3 scripts/collect_fed_records.py <snapshot> [--refresh]

Pages are cached in data/.cache/ (not committed) so reruns reproduce the same snapshot
without refetching; --refresh refetches. Rerunning replaces this script's items only
(ids starting "fed:"), and refuses to touch a frozen snapshot.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import time as time_mod
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

BASE = "https://www.federalreserve.gov"
CALENDAR_URL = f"{BASE}/monetarypolicy/fomccalendars.htm"
CACHE_DIR = snap.REPO_ROOT / "data" / ".cache" / "fed"
SPOT_CHECKS = snap.REPO_ROOT / "tests" / "spot-checks.md"
USER_AGENT = "shadow-fomc-collector/0.1 (research project; public pages only)"
PREFIX = "fed:"
HISTORY_DAYS = 365
RELEASE_TIME = time(14, 0)  # statements, minutes, and SEPs are released at 2:00 p.m. ET


class CollectError(Exception):
    pass


# ---------------------------------------------------------------- fetching

_last_fetch = [0.0]


def fetch(url: str, refresh: bool = False) -> Tuple[str, str]:
    """Return (html, retrieved_at). Cached; at most one request per second."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(url.encode()).hexdigest()[:24]
    body, meta = CACHE_DIR / f"{key}.html", CACHE_DIR / f"{key}.json"
    if body.exists() and meta.exists() and not refresh:
        return body.read_text(), json.loads(meta.read_text())["retrieved_at"]
    wait = 1.0 - (time_mod.time() - _last_fetch[0])
    if wait > 0:
        time_mod.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            text = resp.read().decode("utf-8", errors="replace")
            status = resp.status
    except Exception as e:  # report, don't substitute another source
        raise CollectError(f"could not fetch {url}: {e}")
    _last_fetch[0] = time_mod.time()
    if status != 200:
        raise CollectError(f"{url} returned HTTP {status}")
    retrieved = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    body.write_text(text)
    meta.write_text(json.dumps({"url": url, "retrieved_at": retrieved}))
    return text, retrieved


# ---------------------------------------------------------------- text helpers

def article_lines(page: str) -> List[str]:
    """Visible text lines of the page's article, in order."""
    start = page.find('id="article"')
    if start < 0:
        start = page.find('id="content"')  # e.g. implementation notes
    if start < 0:
        raise CollectError("no article or content element on page")
    s = page[start:]
    end = s.find("Last Update")
    s = s[:end] if end > 0 else s
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S)
    s = re.sub(r"<(p|h\d|li|br|div|tr|td|th)\b[^>]*>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in s.split("\n")]
    return [line for line in lines if line and line != "-->"]


def norm(text: str) -> str:
    """For parsing only: unify hyphens/dashes and spaces."""
    return re.sub(r"\s+", " ", text.replace("‑", "-").replace("–", "-").replace("—", "-"))


def parse_rate(value: str) -> Fraction:
    """'3-1/2' -> 3.5, '4' -> 4, '1/4' -> 0.25."""
    value = value.strip()
    m = re.fullmatch(r"(\d+)-(\d+)/(\d+)", value)
    if m:
        return int(m.group(1)) + Fraction(int(m.group(2)), int(m.group(3)))
    m = re.fullmatch(r"(\d+)/(\d+)", value)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    return Fraction(value)


RATE = r"(?:\d+-\d+/\d+|\d+/\d+|\d+)"


def split_names(names: str) -> List[str]:
    names = re.sub(r"^(were|was)\s+", "", names.strip())
    parts = re.split(r",\s*(?:and\s+)?|\s+and\s+", names)
    return [p.strip() for p in parts if p.strip()]


NAME_WORD = re.compile(r"^[A-Z][A-Za-z'\-]*\.?$")


def looks_like_names(text: str) -> bool:
    names = split_names(text)
    return bool(names) and all(all(NAME_WORD.match(w) for w in n.split()) and len(n.split()) >= 2 for n in names)


def split_dissent_clauses(text: str) -> List[Tuple[List[str], str]]:
    """'A, who preferred X, and B and C, who preferred Y' -> [([A], X), ([B, C], Y)].

    Handles clauses joined by ';', '; and', or ', and', and several names sharing one reason.
    """
    who = r",?\s+who\s+(?=(?:would have )?(?:preferred|supported|favored|wanted)\b)"
    segments = re.split(who, text.strip().rstrip("."))
    if len(segments) < 2:
        raise CollectError(f"could not parse dissent text: {text!r}")
    names = split_names(segments[0])
    clauses = []
    for seg in segments[1:-1]:
        for sep in re.finditer(r"[;,]\s*(?:and\s+)?", seg):
            if looks_like_names(seg[sep.end():]):
                clauses.append((names, seg[:sep.start()].strip()))
                names = split_names(seg[sep.end():])
                break
        else:
            raise CollectError(f"could not split dissent clauses: {text!r}")
    clauses.append((names, segments[-1].strip()))
    return clauses


def classify_dissent(reason: str, pref: Optional[Fraction], change: Optional[Fraction]) -> Dict[str, str]:
    """Return {"type": rate|guidance|unclassified, "lean": hawkish|dovish|unclassified} (D16).

    rate: the dissenter wanted a different rate decision; lean follows the sign.
    guidance: they accepted the rate but objected to the statement's guidance or bias;
    lean follows whether they objected to (or wanted) easing or tightening language.
    """
    r = norm(reason).lower()
    mentions_rate_action = re.search(r"\b(raise|lower|increase|reduce|cut|no change)\b", r)
    if pref is not None and change is not None and pref != change:
        return {"type": "rate", "lean": "hawkish" if pref > change else "dovish"}
    if (pref is not None and change is not None and pref == change) or (pref is None and not mentions_rate_action):
        objected = re.search(r"did not support|opposed|objected|disagreed|not to include|without", r)
        easing = re.search(r"\beas(?:ing|ier)\b|accommodat|dovish", r)
        tightening = re.search(r"\btighten|\bfirming\b|hawkish|restrictive", r)
        if re.search(r"remov|drop|eliminat|withdraw", r):
            lean = "unclassified"  # objecting to removing language flips the lean; leave it to the owner
        elif easing and not tightening:
            lean = "hawkish" if objected else "dovish"
        elif tightening and not easing:
            lean = "dovish" if objected else "hawkish"
        else:
            lean = "unclassified"
        return {"type": "guidance", "lean": lean}
    return {"type": "unclassified", "lean": "unclassified"}


def preferred_change(pref: str) -> Optional[Fraction]:
    p = norm(pref)
    if re.search(r"no change|maintain", p):
        return Fraction(0)
    m = re.search(rf"(raise|lower|increase|reduce|decrease)[^.;]*?\bby ({RATE}) percentage point", p)
    if m:
        sign = 1 if m.group(1) in ("raise", "increase") else -1
        return sign * parse_rate(m.group(2))
    return None


# ---------------------------------------------------------------- statements

def parse_statement(page: str) -> dict:
    lines = article_lines(page)
    if not any("Federal Reserve issues FOMC statement" in line for line in lines[:6]):
        raise CollectError("page is not an FOMC meeting statement")
    try:
        end = next(i for i, line in enumerate(lines) if line.startswith("For media inquiries"))
    except StopIteration:
        raise CollectError("statement end ('For media inquiries') not found")
    body = [
        line for line in lines[:end]
        if not re.match(r"^(id=|[A-Z][a-z]+ \d{1,2}, \d{4}$|Federal Reserve issues FOMC statement|For release at|Share$)", line)
    ]
    release = next((line for line in lines[:6] if line.startswith("For release at")), "")
    text = norm(" ".join(body))

    ranges = re.findall(rf"target range for the federal funds rate (?:by {RATE} percentage point )?(?:at|to) ({RATE}) to ({RATE}) percent", text)
    if not ranges:
        raise CollectError("target range not found in statement")
    low, high = (parse_rate(x) for x in ranges[0])

    vote = re.search(r"by a (\d+) ?- ?(\d+) vote", text)  # "10 – 2" (Oct 2026) or "12-0" (Dec 2026)
    # Vote sentences are parsed within their paragraph; names contain initials ("Stephen I. Miran"),
    # so a period is not a reliable sentence end.
    vote_para = norm(next((p for p in body if "Voting for" in p or "Voting against" in p), ""))
    voting_for = None
    m = re.search(r"Voting for (?:the monetary policy|this) action were (.*?)(?:\.\s+Voting against|\.?$)", vote_para)
    if m:
        voting_for = [re.sub(r"^and\s+", "", re.sub(r",\s*(Vice )?Chair(man)?$", "", n.strip())).strip()
                      for n in re.split(r";\s*", m.group(1)) if n.strip()]

    dissents = []
    m = re.search(r"Voting against (?:the monetary policy action|this action|the action) (?:were|was) (.*?)\.?$", vote_para)
    if m:
        for names, reason in split_dissent_clauses(m.group(1)):
            for name in names:
                dissents.append({"name": name, "reason": reason, "preferred_change": preferred_change(reason)})
    if vote and len(dissents) != int(vote.group(2)):
        raise CollectError(f"statement vote has {vote.group(2)} against but {len(dissents)} dissenters were parsed")
    return {
        "release": release,
        "paragraphs": body,
        "target_range": [low, high],
        "vote_for": int(vote.group(1)) if vote else (len(voting_for) if voting_for is not None else None),
        "vote_against": int(vote.group(2)) if vote else len(dissents),
        "voting_for": voting_for,
        "dissents": dissents,
    }


# ---------------------------------------------------------------- minutes

def parse_minutes(page: str) -> dict:
    lines = article_lines(page)
    text = "\n".join(norm(line) for line in lines)
    end = text.find("It was agreed that the next meeting")
    region = text[:end] if end > 0 else text
    # Each vote list is its own line; names contain initials, so match to the end of the line.
    votes = list(re.finditer(r"Voting for this action: ([^\n]*?)\.?[ \t]*\n\s*Voting against this action: ([^\n]*?)\.?[ \t]*(?:\n|$)", region))
    if not votes:
        raise CollectError("policy vote not found in minutes")
    v = votes[-1]  # the monetary policy vote is the last one before the next-meeting line
    voters_for = split_names(v.group(1))
    voters_against = []
    if not v.group(2).strip().startswith("None"):
        against = v.group(2)
        if re.search(r"\bwho\b", against):
            for names, _ in split_dissent_clauses(against):
                voters_against += names
        else:
            voters_against = split_names(against)

    try:
        a = lines.index("Attendance")
    except ValueError:
        raise CollectError("attendance section not found in minutes")
    chair = vice = None
    members, alternates, other_presidents = [], [], []
    for line in lines[a + 1:a + 40]:
        if "Alternate Members of the Committee" in line:
            alternates = split_names(line.split(", Alternate Members")[0])
            continue
        if "Presidents of the Federal Reserve Banks" in line:
            other_presidents = split_names(line.split(", Presidents of")[0])
            break
        if alternates:
            continue
        if line.endswith(", Chairman") or line.endswith(", Chair"):
            chair = line.rsplit(",", 1)[0].strip()
            members.append(chair)
        elif line.endswith(", Vice Chair") or line.endswith(", Vice Chairman"):
            vice = line.rsplit(",", 1)[0].strip()
            members.append(vice)
        else:
            members.append(line)
    return {
        "voters_for": voters_for,
        "voters_against": voters_against,
        "chair": chair,
        "vice_chair": vice,
        "attending_members": members,
        "alternates": alternates,
        "other_presidents": other_presidents,
    }


# ---------------------------------------------------------------- SEP

def table_cells(table: str) -> List[List[str]]:
    rows = []
    for row in re.findall(r"<tr\b.*?</tr>", table, flags=re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).replace("\xa0", " ").strip()
                 for c in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row, flags=re.S)]
        rows.append(cells)
    return rows


def parse_sep(page: str, meeting_date: Optional[str] = None) -> dict:
    tables = [table_cells(t) for t in re.findall(r"<table\b.*?</table>", page, flags=re.S)]
    summary = next((t for t in tables if t and t[0][:2] == ["Variable", "Median1"]), None)
    dots_table = next((t for t in tables if t and t[0] and t[0][0].startswith("Midpoint of target range")), None)
    if summary is None or dots_table is None:
        raise CollectError("SEP summary table or dot plot table not found")
    horizons = summary[1][:len(summary[1]) // 3] if len(summary[1]) >= 6 else summary[1]
    n = len(horizons)
    variables = {}
    for row in summary[2:]:
        if len(row) != 1 + 3 * n or row[0].endswith("projection"):
            continue
        name = re.sub(r"\d+$", "", row[0]).strip()
        variables[name] = {
            "median": dict(zip(horizons, row[1:1 + n])),
            "central_tendency": dict(zip(horizons, row[1 + n:1 + 2 * n])),
            "range": dict(zip(horizons, row[1 + 2 * n:1 + 3 * n])),
        }
    dot_horizons = dots_table[0][1:]
    dots: Dict[str, Dict[str, int]] = {h: {} for h in dot_horizons}
    for row in dots_table[1:]:
        for h, count in zip(dot_horizons, row[1:]):
            if count:
                dots[h][row[0]] = int(count)
    totals = {h: sum(c.values()) for h, c in dots.items()}
    fed_funds = next((k for k in variables if k.lower().startswith("federal funds rate")), None)
    if fed_funds is None:
        raise CollectError("federal funds rate row not found in SEP summary table")
    # The page's own sentence about how many participants submitted (used by the verifier as an
    # independent count), e.g. "Eighteen participants submitted information ...; one of these ...".
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
    notes = re.findall(r"[A-Z][a-z]+(?:-[a-z]+)? participants submitted information in conjunction with the [^;.]*?, \d{4}, meeting[^.]*\.", text)
    note = None
    if meeting_date:
        d = date.fromisoformat(meeting_date)
        note = next((n for n in notes if d.strftime("%B") in n and str(d.year) in n), None)
    elif notes:
        note = notes[-1]
    return {"horizons": horizons, "variables": variables, "fed_funds_variable": fed_funds,
            "dots": dots, "participants_per_horizon": totals,
            "participants_note": note}


# ---------------------------------------------------------------- calendar

def parse_calendar(page: str) -> dict:
    statements = sorted({d for d in re.findall(r"/newsevents/pressreleases/monetary(\d{8})a\.htm", page)})
    seps = sorted(set(re.findall(r"/monetarypolicy/fomcprojtabl(\d{8})\.htm", page)))
    minutes_release = {}
    for d, released in re.findall(r"fomcminutes(\d{8})\.htm.*?Released ([A-Z][a-z]+ \d{1,2}, \d{4})", page, flags=re.S):
        minutes_release.setdefault(d, datetime.strptime(released, "%B %d, %Y").date().isoformat())
    iso = lambda d: f"{d[:4]}-{d[4:6]}-{d[6:]}"  # noqa: E731
    return {"statements": [iso(d) for d in statements], "seps": [iso(d) for d in seps],
            "minutes_release": {iso(k): v for k, v in minutes_release.items()}}


def stamp(d: str) -> str:
    return datetime.combine(date.fromisoformat(d), RELEASE_TIME, tzinfo=snap.ET).isoformat()


def ymd(d: str) -> str:
    return d.replace("-", "")


# ---------------------------------------------------------------- build

def as_json(obj) -> bytes:
    def default(o):
        if isinstance(o, Fraction):
            return float(o)
        raise TypeError(repr(o))
    return (json.dumps(obj, indent=2, ensure_ascii=False, default=default) + "\n").encode()


def remove_own_items(snapshot_dir: Path) -> int:
    if (snapshot_dir / snap.FROZEN).exists():
        raise CollectError(f"{snapshot_dir.name} is frozen; collection would change it")
    manifest = snap.read_manifest(snapshot_dir)
    keep, removed = [], 0
    for it in manifest["items"]:
        if it["id"].startswith(PREFIX):
            (snapshot_dir / it["path"]).unlink(missing_ok=True)
            removed += 1
        else:
            keep.append(it)
    manifest["items"] = keep
    snap.write_manifest(snapshot_dir, manifest)
    return removed


def collect(name: str, refresh: bool = False, snapshot_dir: Optional[Path] = None) -> dict:
    meetings = snap.load_meetings()
    if name not in meetings:
        raise CollectError(f"unknown snapshot {name!r}; register it with snapshot.py add-meeting")
    meeting = meetings[name]
    snapshot_dir = snapshot_dir or snap.SNAPSHOTS_DIR / name
    if not snapshot_dir.exists():
        snap.init_snapshot(snapshot_dir, name, meeting)
    cutoffs = snap.compute_cutoffs(meeting)
    start = date.fromisoformat(meeting["meeting_start"])

    cal_page, _ = fetch(CALENDAR_URL, refresh)
    cal = parse_calendar(cal_page)
    pages = {}

    def statement(d: str) -> Optional[Tuple[dict, str, str]]:
        url = f"{BASE}/newsevents/pressreleases/monetary{ymd(d)}a.htm"
        page, retrieved = fetch(url, refresh)
        try:
            return parse_statement(page), url, retrieved
        except CollectError as e:
            if "not an FOMC meeting statement" in str(e):
                return None
            raise CollectError(f"{url}: {e}")

    # Meeting statements released before the data cutoff (skip non-meeting "a" releases).
    candidates = [d for d in cal["statements"]
                  if datetime.fromisoformat(stamp(d)) < cutoffs.data and date.fromisoformat(d) < start]
    history_start = start - timedelta(days=HISTORY_DAYS)
    for d in reversed(candidates):  # newest first; one meeting before the window gives the first change
        parsed = statement(d)
        if parsed:
            pages[d] = parsed
            if date.fromisoformat(d) < history_start:
                break
    if not pages:
        raise CollectError("no previous meeting statement found")
    previous = max(pages)
    prev_stmt, prev_url, prev_retrieved = pages[previous]

    removed = remove_own_items(snapshot_dir)
    added, notes = [], []

    def add(id_, type_, title, url, published, retrieved, path, content: bytes, **extra):
        item = {"id": PREFIX + id_, "type": type_, "title": title, "source_url": url,
                "published_at": published, "retrieved_at": retrieved, "path": path, **extra}
        snap.add_item(snapshot_dir, meeting, item, content)
        added.append(item["id"])

    # 1. Previous statement, word for word (paragraphs as published).
    add(f"statement-{previous}", "statement", f"FOMC statement, {previous}", prev_url, stamp(previous),
        prev_retrieved, f"items/fed_records/statement-{previous}.md",
        ("\n\n".join(prev_stmt["paragraphs"]) + "\n").encode())

    # 2. Implementation note.
    note_url = f"{BASE}/newsevents/pressreleases/monetary{ymd(previous)}a1.htm"
    note_page, note_retrieved = fetch(note_url, refresh)
    all_note_lines = article_lines(note_page)
    first = next((i for i, line in enumerate(all_note_lines) if line.startswith("Implementation Note issued")), None)
    if first is None:
        raise CollectError(f"{note_url}: implementation note heading not found")
    note_lines = [line for line in all_note_lines[first:]
                  if not re.match(r"^(Share$|For release at|For media inquiries)", line)]
    add(f"implementation-note-{previous}", "implementation_note", f"Implementation note, {previous}", note_url,
        stamp(previous), note_retrieved, f"items/fed_records/implementation-note-{previous}.md",
        ("\n\n".join(note_lines) + "\n").encode())

    # 3. Latest SEP released before the cutoff.
    sep_dates = [d for d in cal["seps"] if datetime.fromisoformat(stamp(d)) < cutoffs.data and date.fromisoformat(d) < start]
    sep_info = None
    if sep_dates:
        sd = sep_dates[-1]
        sep_url = f"{BASE}/monetarypolicy/fomcprojtabl{ymd(sd)}.htm"
        sep_page, sep_retrieved = fetch(sep_url, refresh)
        sep_info = parse_sep(sep_page, sd)
        if len(set(sep_info["participants_per_horizon"].values())) != 1:
            notes.append(f"SEP {sd}: dot counts differ across horizons {sep_info['participants_per_horizon']}")
        add(f"sep-{sd}", "sep", f"Summary of Economic Projections, {sd}", sep_url, stamp(sd), sep_retrieved,
            f"items/fed_records/sep-{sd}.json", as_json({"meeting": sd, **sep_info}))
    else:
        notes.append("no SEP found before the cutoff")

    # 4. Vote records for the last 12 months, with dissent direction.
    ordered = sorted(pages)
    for i, d in enumerate(ordered):
        st, url, retrieved = pages[d]
        prev_low = pages[ordered[i - 1]][0]["target_range"][0] if i > 0 else None
        change = st["target_range"][0] - prev_low if prev_low is not None else None
        dissents = []
        for dz in st["dissents"]:
            dz.update(classify_dissent(dz["reason"], dz["preferred_change"], change))
            dissents.append(dz)
        if date.fromisoformat(d) < history_start:
            continue  # fetched only to compute the first change
        add(f"vote-record-{d}", "vote_record", f"Vote record, {d}", url, stamp(d), retrieved,
            f"items/fed_records/vote-record-{d}.json", as_json({
                "meeting": d, "target_range": st["target_range"], "change": change,
                "vote_for": st["vote_for"], "vote_against": st["vote_against"],
                "voting_for": st["voting_for"], "dissents": dissents}))

    # 5. Roster: voters at the previous meeting (from its minutes), flagged for checking.
    roster_notes = ["Roster is the previous meeting's voters; check for Board changes or alternates since then."]
    if start.month == 1 or date.fromisoformat(previous).year != start.year:
        roster_notes.append("FIRST MEETING OF THE YEAR: rotating Reserve Bank voters change — set the roster by hand.")
    def released_before_cutoff(d: str) -> Optional[str]:
        r = cal["minutes_release"].get(d)
        return r if r and datetime.fromisoformat(stamp(r)) < cutoffs.data else None

    def minutes_roster(d: str, released: str, st: dict) -> Tuple[dict, str, str]:
        min_url = f"{BASE}/monetarypolicy/fomcminutes{ymd(d)}.htm"
        min_page, min_retrieved = fetch(min_url, refresh)
        mins = parse_minutes(min_page)
        add(f"minutes-{d}", "minutes", f"FOMC minutes, {d} meeting", min_url, stamp(released),
            min_retrieved, f"items/fed_records/minutes-{d}.md", ("\n\n".join(article_lines(min_page)) + "\n").encode())
        voters = mins["voters_for"] + mins["voters_against"]
        if st["vote_for"] is not None and len(voters) != st["vote_for"] + st["vote_against"]:
            raise CollectError(f"{min_url}: minutes list {len(voters)} voters but the statement vote was "
                               f"{st['vote_for']}-{st['vote_against']}")
        return ({"voters": voters, "chair": mins["chair"], "vice_chair": mins["vice_chair"],
                 "alternates": mins["alternates"], "non_voting_presidents": mins["other_presidents"],
                 "source": f"minutes of the {d} meeting"}, min_url, min_retrieved)

    roster = None
    released = released_before_cutoff(previous)
    earlier = next(((d, released_before_cutoff(d)) for d in sorted(pages, reverse=True)
                    if d != previous and released_before_cutoff(d)), None)
    if released:
        roster, roster_url, roster_retrieved = minutes_roster(previous, released, prev_stmt)
        roster_published = stamp(released)
    elif prev_stmt["voting_for"] is None and earlier:
        d, rel = earlier
        roster, roster_url, roster_retrieved = minutes_roster(d, rel, pages[d][0])
        roster_published = stamp(rel)
        prev_dissenters = [x["name"] for x in prev_stmt["dissents"]]
        missing = [n for n in prev_dissenters if n not in roster["voters"]]
        roster_notes.append(f"Minutes for {previous} are not released before the cutoff (or not yet). Roster taken from "
                            f"the {d} minutes. Rerun after the {previous} minutes are released.")
        if missing:
            roster_notes.append(f"{previous} dissenters not in that roster: {', '.join(missing)} — membership changed; set by hand.")
    elif prev_stmt["voting_for"] is not None:
        voters = prev_stmt["voting_for"] + [d["name"] for d in prev_stmt["dissents"]]
        roster = {"voters": voters, "chair": None, "vice_chair": None, "alternates": [],
                  "non_voting_presidents": [], "source": f"statement of the {previous} meeting"}
        roster_notes.append(f"Minutes for {previous} not released before the cutoff; roster taken from the statement, Chair not identified.")
        roster_published, roster_url, roster_retrieved = stamp(previous), prev_url, prev_retrieved
    if roster is None:
        raise CollectError(f"minutes for {previous} are not released before the cutoff and its statement does not "
                           "list voters — the roster must be entered by hand")
    roster["notes"] = roster_notes
    add("roster", "roster", f"Voting roster for the {meeting['meeting_end']} meeting", roster_url, roster_published,
        roster_retrieved, "items/fed_records/roster.json", as_json({"meeting": meeting["meeting_end"], **roster}))

    errors = snap.validate(snapshot_dir, meeting)
    if errors:
        raise CollectError("snapshot failed validation:\n  " + "\n  ".join(errors))
    write_spot_checks(name, previous, prev_url, roster, sep_dates[-1] if sep_dates else None, pages, history_start)
    return {"snapshot": name, "previous_meeting": previous, "removed": removed, "added": added,
            "roster": roster, "notes": notes + roster_notes}


def write_spot_checks(name, previous, prev_url, roster, sep_date, pages, history_start) -> None:
    begin, end = f"<!-- begin {name} -->", f"<!-- end {name} -->"
    existing = SPOT_CHECKS.read_text() if SPOT_CHECKS.exists() else (
        "# Spot checks (AC2)\n\nManual checks against federalreserve.gov. Tick each box after checking; "
        "rerunning the collector keeps an existing section unchanged.\n")
    if begin in existing:
        return
    dissent_meetings = [d for d in sorted(pages) if date.fromisoformat(d) >= history_start and pages[d][0]["dissents"]]
    lines = [begin, f"## {name}", "",
             f"- [ ] Previous statement ({previous}) matches [the Fed's page]({prev_url}) word for word",
             f"- [ ] Roster ({len(roster['voters'])} voters, from {roster['source']}) is right for this meeting; "
             f"Chair: {roster['chair'] or 'not identified'}",
             "- [ ] No Board changes or alternates between the previous meeting and this one"]
    if sep_date:
        lines.append(f"- [ ] SEP ({sep_date}) medians and dot counts match "
                     f"[the projection materials]({BASE}/monetarypolicy/fomcprojtabl{ymd(sep_date)}.htm)")
    for d in dissent_meetings:
        names = ", ".join(f"{x['name']} ({x['type']}, {x['lean']})" for x in pages[d][0]["dissents"])
        lines.append(f"- [ ] Dissents {d}: {names} — [statement]({pages[d][1]})")
    lines += [end, ""]
    SPOT_CHECKS.parent.mkdir(parents=True, exist_ok=True)
    SPOT_CHECKS.write_text(existing.rstrip("\n") + "\n\n" + "\n".join(lines))


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Collect official Fed records into a snapshot (issue #2).")
    parser.add_argument("snapshot")
    parser.add_argument("--refresh", action="store_true", help="refetch pages instead of using the cache")
    args = parser.parse_args(argv)
    try:
        result = collect(args.snapshot, args.refresh)
    except (CollectError, snap.SnapshotError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    r = result["roster"]
    print(f"{result['snapshot']}: previous meeting {result['previous_meeting']}; "
          f"replaced {result['removed']} items, added {len(result['added'])}")
    print(f"  roster ({len(r['voters'])}, from {r['source']}): {', '.join(r['voters'])}")
    print(f"  Chair: {r['chair']}; alternates: {', '.join(r['alternates']) or 'none listed'}")
    for n in result["notes"]:
        print(f"  NOTE: {n}")
    import verify_snapshot  # every collector ends by verifying all snapshots (D17)
    return verify_snapshot.main([])


if __name__ == "__main__":
    sys.exit(main())
