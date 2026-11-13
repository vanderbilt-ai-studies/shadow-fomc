#!/usr/bin/env python3
"""Collect voting members' speeches, testimony, and dissent statements into a snapshot (issue #3).

For each voter on the snapshot's roster (from collect_fed_records.py), this adds (SPEC D7):
  - up to the 10 most recent speeches, testimony, interviews, or essays published in the
    6 months before the Fed-communication cutoff, and
  - every dissent statement the member published in the 12 months before the meeting.
Text is stored in the member's own words (no summarizing), with title, date, venue, and URL.

Sources: Board members come from the Board's speech and testimony feeds; Reserve Bank
presidents come from their bank's site, configured in data/member-sources.json.

Usage:
    python3 scripts/collect_speeches.py <snapshot> [--refresh]
Rerunning replaces this script's items only (ids starting "speech:"); a frozen snapshot is
never touched. Ends by running scripts/verify_snapshot.py (D17).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import date, datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
from typing import Callable, Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collect_fed_records as fed  # noqa: E402  (shared fetch cache and rate limit)
import snapshot as snap  # noqa: E402

PREFIX = "speech:"
SOURCES_FILE = snap.REPO_ROOT / "data" / "member-sources.json"
WINDOW_MONTHS = 6
MAX_PER_MEMBER = 10
NON_ECONOMY_SLOTS = 2  # D21
FLOOR = 4  # D19
DISSENT_HISTORY_DAYS = 365
MIN_TEXT_CHARS = 1500
BOILERPLATE = re.compile(
    r"Official websites use|\.gov website belongs|secure \.gov|Learn about the work of|Monthly survey of|"
    r"Subscribe|cookies|JavaScript|All rights reserved|Back to top", re.I)


class SpeechError(Exception):
    pass


# ---------------------------------------------------------------- helpers

def months_before(d: date, months: int) -> date:
    y, m = divmod(d.year * 12 + d.month - 1 - months, 12)
    m += 1
    last_day = (date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)).day
    return date(y, m, min(d.day, last_day))


def slug_date(yymmdd: str) -> str:
    return f"20{yymmdd[:2]}-{yymmdd[2:4]}-{yymmdd[4:6]}"


def surname(member: str) -> str:
    return member.split()[-1]


def member_slug(member: str) -> str:
    return re.sub(r"[^a-z]+", "-", surname(member).lower()).strip("-")


def entry(member, title, url, published, kind, venue=""):
    return {"member": member, "title": " ".join(html.unescape(title or "").split()), "url": url,
            "published": published, "kind": kind, "venue": " ".join(html.unescape(venue or "").split())}


def kind_from(title: str, url: str, default: str = "speech") -> str:
    t = f"{title} {url}".lower()
    if "dissent" in t or "fomc-meeting-vote" in t or "fomc meeting vote" in t:
        return "dissent_statement"
    return default


class _Paragraphs(HTMLParser):
    def __init__(self, container_id: Optional[str]):
        super().__init__(convert_charrefs=True)
        self.container_id, self.inside = container_id, container_id is None
        self.skip, self.current, self.paragraphs, self.title, self._in_title = 0, None, [], "", False

    def handle_starttag(self, tag, attrs):
        if self.container_id and dict(attrs).get("id") == self.container_id:
            self.inside = True
        if tag in ("script", "style", "nav", "footer"):
            self.skip += 1
        if tag == "title":
            self._in_title = True
        if tag == "p" and self.inside and not self.skip:
            self.current = []

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer") and self.skip:
            self.skip -= 1
        if tag == "title":
            self._in_title = False
        if tag == "p" and self.current is not None:
            self.paragraphs.append(" ".join("".join(self.current).split()))
            self.current = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self.current is not None:
            self.current.append(data)


def extract_text(page: str, container_id: Optional[str] = None) -> Dict[str, object]:
    parser = _Paragraphs(container_id)
    parser.feed(page)
    paras = [p for p in parser.paragraphs if len(p) >= 40 and not BOILERPLATE.search(p)]
    title = re.split(r"\s+[|–-]\s+(?:Federal Reserve|FRB|Cleveland Fed|Dallas Fed|Philadelphia Fed|Minneapolis Fed|"
                     r"Federal Reserve Bank|Board of Governors)", " ".join(parser.title.split()))[0]
    return {"title": title, "paragraphs": paras}


# ---------------------------------------------------------------- source adapters

def board_entries(members: List[str], refresh: bool) -> List[dict]:
    out = []
    for feed, kind in (("ne-speeches.json", "speech"), ("ne-testimony.json", "testimony")):
        page, _ = fed.fetch(f"{fed.BASE}/json/{feed}", refresh)
        for x in json.loads(page.lstrip("﻿")):
            if "d" not in x:
                continue
            link = x.get("l") or ""
            if not link:  # no text posted (e.g. video-only or stub)
                continue
            for m in members:
                if m in x.get("s", ""):
                    try:
                        when = datetime.strptime(x["d"], "%m/%d/%Y %I:%M:%S %p").replace(tzinfo=snap.ET).isoformat()
                    except ValueError:  # date only: kept as a bare date (end-of-day rule, D13)
                        when = datetime.strptime(x["d"].split()[0], "%m/%d/%Y").date().isoformat()
                    out.append(entry(m, x.get("t", ""), fed.BASE + link, when,
                                     kind_from(x.get("t", ""), link, kind), x.get("lo", "")))
    return out


def ny_entries(member: str, cfg: dict, refresh: bool) -> List[dict]:
    page, _ = fed.fetch("https://www.newyorkfed.org/newsevents/speeches/index", refresh)
    out = {}
    for m in re.finditer(rf'href="(/newsevents/speeches/\d{{4}}/{cfg["prefix"]}(\d{{6}})[a-z]?)"[^>]*>(.*?)</a>', page, re.S):
        title = re.sub(r"<[^>]+>", "", m.group(3))
        out[m.group(1)] = entry(member, re.sub(r"^\w+:\s*", "", title), "https://www.newyorkfed.org" + m.group(1),
                                slug_date(m.group(2)), kind_from(title, m.group(1)))
    return list(out.values())


def cle_entries(member: str, cfg: dict, refresh: bool) -> List[dict]:
    page, _ = fed.fetch("https://www.clevelandfed.org/sitemap.xml", refresh)
    out = []
    for url, d, slug in re.findall(r"<loc>(https://www\.clevelandfed\.org/collections/speeches/\d{4}/sp-(\d{8})-([^<]+))</loc>", page):
        out.append(entry(member, "", url, f"{d[:4]}-{d[4:6]}-{d[6:]}", kind_from(slug, url)))  # title from the page
    return out


MONTH_DATE = r"((?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4})"


def mpls_entries(member: str, cfg: dict, refresh: bool) -> List[dict]:
    out = {}
    for path in (f"/people/{cfg['person']}",):  # lists speeches and essays back past the 6-month window
        page, _ = fed.fetch("https://www.minneapolisfed.org" + path, refresh)
        for m in re.finditer(r'href="(/(speeches|article)/\d{4}/[^"#?]+)"[^>]*>(.*?)</a>', page, re.S):
            if m.group(1) in out:
                continue
            after = page[m.end():m.end() + 800]
            d = re.search(MONTH_DATE, re.sub(r"<[^>]+>", " ", after))
            if not d:
                continue
            title = re.sub(r"<[^>]+>", "", m.group(3)).strip()
            default = "essay" if m.group(2) == "article" else "speech"
            out[m.group(1)] = entry(member, title, "https://www.minneapolisfed.org" + m.group(1),
                                    datetime.strptime(d.group(1), "%B %d, %Y").date().isoformat(),
                                    kind_from(title, m.group(1), default))
    return list(out.values())


def dal_entries(member: str, cfg: dict, refresh: bool) -> List[dict]:
    page, _ = fed.fetch(f"https://www.dallasfed.org/news/speeches/{cfg['slug']}", refresh)
    out = {}
    pattern = rf'href="(/news/(?:speeches/{cfg["slug"]}/\d{{4}}/{cfg["prefix"]}(\d{{6}})|releases/\d{{4}}/nr(\d{{6}})dissent))"[^>]*>(.*?)</a>'
    for m in re.finditer(pattern, page, re.S):
        title = re.sub(r"<[^>]+>", "", m.group(4)).strip()
        d = slug_date(m.group(2) or m.group(3))
        out[m.group(1)] = entry(member, title, "https://www.dallasfed.org" + m.group(1), d, kind_from(title, m.group(1)))
    return list(out.values())


def phl_entries(member: str, cfg: dict, refresh: bool) -> List[dict]:
    page, _ = fed.fetch(f"https://www.philadelphiafed.org/the-economy/{cfg['page']}", refresh)
    out = {}
    for path, d, slug in re.findall(r'href="(/the-economy/[a-z-]+/(\d{6})-([^"#?]+))"', page):
        out[path] = entry(member, "", "https://www.philadelphiafed.org" + path,  # title from the page
                          slug_date(d), kind_from(slug, path))
    return list(out.values())


ADAPTERS: Dict[str, Callable[[str, dict, bool], List[dict]]] = {
    "ny": ny_entries, "cle": cle_entries, "mpls": mpls_entries, "dal": dal_entries, "phl": phl_entries}
CONTAINER = {"www.federalreserve.gov": "article"}


# ---------------------------------------------------------------- press conferences (D19)

PDF_TOOL_SRC = snap.REPO_ROOT / "scripts" / "tools" / "pdf_text.swift"
PDF_TOOL_BIN = snap.REPO_ROOT / "data" / ".cache" / "bin" / "pdf_text"


def pdf_text(pdf_bytes: bytes) -> str:
    """Text of a PDF via macOS PDFKit (scripts/tools/pdf_text.swift, compiled once and cached)."""
    import subprocess
    import tempfile
    if not PDF_TOOL_BIN.exists():
        PDF_TOOL_BIN.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["swiftc", "-O", str(PDF_TOOL_SRC), "-o", str(PDF_TOOL_BIN)], check=True)
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(pdf_bytes)
        f.flush()
        return subprocess.run([str(PDF_TOOL_BIN), f.name], check=True, capture_output=True, text=True).stdout


def fetch_pdf(url: str, refresh: bool) -> tuple:
    """Fetch a PDF and return (text, retrieved_at), caching the extracted text."""
    import hashlib
    import urllib.request
    key = hashlib.sha256(url.encode()).hexdigest()[:24]
    txt, meta = fed.CACHE_DIR / f"{key}.txt", fed.CACHE_DIR / f"{key}.json"
    if txt.exists() and meta.exists() and not refresh:
        return txt.read_text(), json.loads(meta.read_text())["retrieved_at"]
    req = urllib.request.Request(url, headers={"User-Agent": fed.USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
    except Exception as e:
        raise fed.CollectError(f"could not fetch {url}: {e}")
    retrieved = datetime.now(snap.ET).replace(microsecond=0).isoformat()
    text = pdf_text(data)
    fed.CACHE_DIR.mkdir(parents=True, exist_ok=True)
    txt.write_text(text)
    meta.write_text(json.dumps({"url": url, "retrieved_at": retrieved}))
    return text, retrieved


def press_conferences(refresh: bool) -> List[dict]:
    """Every press conference on the Fed calendar: date and transcript URL."""
    page, _ = fed.fetch(fed.CALENDAR_URL, refresh)
    days = sorted(set(re.findall(r"/monetarypolicy/fomcpres+conf(\d{8})\.htm", page)))
    return [{"date": f"{d[:4]}-{d[4:6]}-{d[6:]}",
             "url": f"{fed.BASE}/mediacenter/files/FOMCpresconf{d}.pdf"} for d in days]


def presconf_speaker(text: str) -> Optional[str]:
    m = re.search(r"Transcript of (?:Chair|Chairman|Chairwoman)\s+([A-Z][A-Za-z'\-]+)", text)
    return m.group(1) if m else None


# ---------------------------------------------------------------- topics (D20)

ECON_TERMS = [r"monetary policy", r"inflation", r"interest rates?", r"federal funds", r"policy rate", r"labor market",
              r"unemployment", r"employment", r"economic outlook", r"the economy", r"\bGDP\b", r"price stability",
              r"dual mandate", r"\bFOMC\b", r"tariffs?", r"recession", r"consumer spending", r"wage growth"]
OTHER_TERMS = [r"supervision", r"supervisory", r"regulation", r"regulatory", r"capital requirements?", r"stress tests?",
               r"community banks?", r"stablecoins?", r"payments? system", r"fintech",
               r"cyber", r"consumer protection", r"financial literacy", r"resolution planning", r"liquidity rules?"]
# D24: "AI" is not an off-topic signal. An item that discusses any of these is economy regardless of other topics.
CORE_MACRO_TERMS = [r"labou?r (?:market|demand|supply|force)s?", r"productivity", r"\bwages?\b", r"inflation"]
CORE_MACRO_MIN = 5  # total mentions in the text that count as "discusses"


TOPIC_CALLS_FILE = snap.REPO_ROOT / "data" / "topic-calls.json"
TOPIC_CALLS = json.loads(TOPIC_CALLS_FILE.read_text()).get("items", {}) if TOPIC_CALLS_FILE.exists() else {}


def classify_topic(title: str, paragraphs: List[str]) -> dict:
    """economy | other | unclear, with the term counts behind the call (title terms count 5x)."""
    body = " ".join(paragraphs)

    def score(terms):
        return sum(len(re.findall(t, body, re.I)) + 5 * len(re.findall(t, title, re.I)) for t in terms)
    econ, other = score(ECON_TERMS), score(OTHER_TERMS)
    core = sum(len(re.findall(t, body, re.I)) for t in CORE_MACRO_TERMS)
    share = econ / (econ + other) if econ + other else 0.0
    if core >= CORE_MACRO_MIN:
        topic = "economy"  # D24
    elif econ >= 8 and share >= 0.6:
        topic = "economy"
    elif econ < 3 or share <= 0.3:
        topic = "other"
    else:
        topic = "unclear"
    return {"topic": topic, "econ_terms": econ, "other_terms": other, "core_macro_terms": core}


# ---------------------------------------------------------------- selection (D7, D18-D20)

def published_date(e: dict) -> date:
    return date.fromisoformat(e["published"][:10])


def select_member(member: str, candidates: List[dict], cutoff: datetime, meeting_start: date,
                  fetch_text: Callable[[dict], Optional[dict]]) -> tuple:
    """Return (kept entries, log entries, window note) for one member.

    Dissent statements from the past 12 months are always kept. Other items: text items
    (video-only excluded, D18) in the 6-month window, or 12 months if fewer than 4 (D19),
    ranked economy > unclear > other, then most recent, capped at 10 (D20).
    """
    log, kept = [], []
    six = months_before(cutoff.date(), WINDOW_MONTHS)
    twelve = months_before(cutoff.date(), 12)
    dissent_start = meeting_start - timedelta(days=DISSENT_HISTORY_DAYS)

    def note(e, decision, reason, **extra):
        log.append({"member": member, "date": e["published"][:10], "title": e["title"], "url": e["url"],
                    "type": e["kind"], "decision": decision, "reason": reason, **extra})

    pool = sorted((e for e in candidates if snap.parse_published(e["published"]) < cutoff),
                  key=lambda e: e["published"], reverse=True)
    eligible = []
    for e in pool:
        d = published_date(e)
        if e["kind"] == "dissent_statement":
            if d < dissent_start:
                continue
        elif d < twelve:
            continue
        text = fetch_text(e)
        if text is None or "error" in text:
            note(e, "excluded", text["error"] if text else "page unavailable")
            continue
        e["title"] = e["title"] or text["title"] or e["url"]
        chars = len(" ".join(text["paragraphs"]))
        floor = 500 if e["kind"] == "dissent_statement" else MIN_TEXT_CHARS
        if chars < floor:
            note(e, "excluded", f"video-only or no text ({chars} characters) — D18")
            continue
        e["text"] = text
        if e["kind"] == "dissent_statement":
            kept.append(e)
            note(e, "included", "dissent statement")
            continue
        e["topic"] = classify_topic(e["title"] or text["title"], text["paragraphs"])
        call = TOPIC_CALLS.get(e["url"], {}).get("call")
        if call in ("economy", "other"):
            e["topic"] = {**e["topic"], "topic": call, "called_by": "owner"}
        eligible.append(e)

    in_six = [e for e in eligible if published_date(e) >= six]
    extended = len(in_six) < FLOOR
    window = f"12 months (only {len(in_six)} eligible items in 6 months) — D19" if extended else "6 months"

    def newest(items):
        return sorted(items, key=lambda e: e["published"], reverse=True)

    # D20/D21: economy items first, newest first, reaching back up to 12 months for anyone.
    economy = newest(e for e in eligible if e["topic"]["topic"] == "economy")
    chosen = economy[:MAX_PER_MEMBER]
    for e in economy[MAX_PER_MEMBER:]:
        note(e, "excluded", f"over the cap of {MAX_PER_MEMBER} (topic economy) — D20", **e["topic"])
    reached_back = [e for e in chosen if published_date(e) < six and not extended]
    if reached_back:
        window += f"; economy reached back to 12 months for {len(reached_back)} item(s) — D21"

    # Then non-economy items (unclear before other), from the member's window, at most NON_ECONOMY_SLOTS.
    non_economy = [e for e in eligible if e["topic"]["topic"] != "economy"]
    in_window = [e for e in non_economy if extended or published_date(e) >= six]
    for e in non_economy:
        if e not in in_window:
            note(e, "excluded", "outside the 6-month window (non-economy)", **e["topic"])
    ranked = sorted(newest(in_window), key=lambda e: 0 if e["topic"]["topic"] == "unclear" else 1)
    room = MAX_PER_MEMBER - len(chosen)
    take = min(room, NON_ECONOMY_SLOTS)
    for i, e in enumerate(ranked):
        if i < take:
            chosen.append(e)
        elif i < room:
            note(e, "excluded", f"non-economy limit of {NON_ECONOMY_SLOTS} reached — D21", **e["topic"])
        else:
            note(e, "excluded", f"over the cap of {MAX_PER_MEMBER} (topic {e['topic']['topic']}) — D20", **e["topic"])

    for i, e in enumerate(chosen):
        back = " (reached back — D21)" if e in reached_back else ""
        kept.append(e)
        note(e, "included", f"rank {i + 1}: topic {e['topic']['topic']}{back}", **e["topic"])
    return kept, log, window


# ---------------------------------------------------------------- collect

LOG_DIR = snap.REPO_ROOT / "data" / "collection-logs"


def collect(name: str, refresh: bool = False) -> dict:
    meetings = snap.load_meetings()
    if name not in meetings:
        raise SpeechError(f"unknown snapshot {name!r}")
    meeting = meetings[name]
    d = snap.SNAPSHOTS_DIR / name
    roster_items = [i for i in snap.read_manifest(d)["items"] if i["type"] == "roster"]
    if not roster_items:
        raise SpeechError("no roster in this snapshot — run collect_fed_records.py first")
    voters = json.loads((d / roster_items[0]["path"]).read_text())["voters"]
    cutoff = snap.compute_cutoffs(meeting).fed_communication
    meeting_start = date.fromisoformat(meeting["meeting_start"])
    sources = json.loads(SOURCES_FILE.read_text())["presidents"]

    entries = board_entries(voters, refresh)
    board_members = {e["member"] for e in entries}
    unconfigured = []
    for m in voters:
        if m in sources:
            cfg = sources[m]
            entries += ADAPTERS[cfg["source"]](m, cfg, refresh)
        elif m not in board_members:
            unconfigured.append(m)

    def fetch_text(e: dict) -> Optional[dict]:
        try:
            page, retrieved = fed.fetch(e["url"], refresh)
        except fed.CollectError as err:
            return {"error": f"fetch failed: {err}"}
        host = re.match(r"https?://([^/]+)", e["url"]).group(1)
        text = extract_text(page, CONTAINER.get(host))
        if surname(e["member"]) not in " ".join(text["paragraphs"]) and surname(e["member"]) not in page:
            return {"error": "page doesn't name the member"}
        return {**text, "retrieved_at": retrieved}

    removed = remove_own_items(d)
    summary, log, windows = {}, [], {}
    for member in voters:
        kept, member_log, window = select_member(
            member, [e for e in entries if e["member"] == member], cutoff, meeting_start, fetch_text)
        summary[member], windows[member] = kept, window
        log += member_log

    # Chair's press conferences in the window (D19), credited to whoever was Chair that day.
    six = months_before(cutoff.date(), WINDOW_MONTHS)
    by_surname = {surname(v): v for v in voters}
    for pc in press_conferences(refresh):
        when = datetime.combine(date.fromisoformat(pc["date"]), datetime.min.time().replace(hour=14, minute=30),
                                tzinfo=snap.ET)
        if not (six <= when.date() and when < cutoff):
            continue
        text, retrieved = fetch_pdf(pc["url"], refresh)
        speaker = presconf_speaker(text)
        member = by_surname.get(speaker or "")
        entry_ = entry(member or speaker or "?", f"Press conference transcript, {pc['date']}", pc["url"],
                       when.isoformat(), "press_conference", "FOMC press conference")
        if member is None:
            log.append({"member": speaker, "date": pc["date"], "title": entry_["title"], "url": pc["url"],
                        "type": "press_conference", "decision": "excluded",
                        "reason": f"speaker {speaker!r} is not a voter at this meeting"})
            continue
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n|\f", text) if p.strip()] or [text]
        entry_["text"] = {"title": entry_["title"], "paragraphs": paragraphs, "retrieved_at": retrieved}
        summary[member].append(entry_)
        log.append({"member": member, "date": pc["date"], "title": entry_["title"], "url": pc["url"],
                    "type": "press_conference", "decision": "included", "reason": "Chair's press conference — D19"})

    for member, kept in summary.items():
        for e in kept:
            text = e["text"]
            title = e["title"] or text["title"] or e["url"]
            slug = re.sub(r"[^a-z0-9]+", "-", e["url"].rstrip("/").rsplit("/", 1)[-1].lower()).strip("-")[:60]
            day = e["published"][:10]
            header = "\n".join([f"# {title}", "", f"- Member: {member}", f"- Date: {e['published']}",
                                f"- Venue: {e['venue'] or 'see source'}", f"- Type: {e['kind']}",
                                f"- Topic: {e.get('topic', {}).get('topic', 'n/a')}", f"- Source: {e['url']}"])
            body = "\n\n".join([header] + text["paragraphs"]) + "\n"
            item = {"id": f"{PREFIX}{member_slug(member)}:{day}:{slug}", "type": e["kind"], "title": title,
                    "source_url": e["url"], "published_at": e["published"], "retrieved_at": text["retrieved_at"],
                    "path": f"items/speeches/{member_slug(member)}/{day}-{slug}.md", "member": member}
            if "topic" in e:
                item["topic"] = e["topic"]["topic"]
            snap.add_item(d, meeting, item, body.encode())

    errors = snap.validate(d, meeting)
    if errors:
        raise SpeechError("snapshot failed validation:\n  " + "\n  ".join(errors))
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    (LOG_DIR / f"{name}-speeches.json").write_text(json.dumps(
        {"snapshot": name, "cutoff": cutoff.isoformat(), "windows": windows, "log": log}, indent=1) + "\n")
    return {"snapshot": name, "removed": removed, "summary": summary, "unconfigured": unconfigured,
            "windows": windows, "log": log, "cutoff": cutoff.isoformat()}


def remove_own_items(d: Path) -> int:
    if (d / snap.FROZEN).exists():
        raise SpeechError(f"{d.name} is frozen; collection would change it")
    manifest = snap.read_manifest(d)
    keep = [i for i in manifest["items"] if not i["id"].startswith(PREFIX)]
    for i in manifest["items"]:
        if i["id"].startswith(PREFIX):
            (d / i["path"]).unlink(missing_ok=True)
    removed = len(manifest["items"]) - len(keep)
    manifest["items"] = keep
    snap.write_manifest(d, manifest)
    return removed


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Collect voting members' speeches into a snapshot (issue #3).")
    parser.add_argument("snapshot")
    parser.add_argument("--refresh", action="store_true", help="refetch pages instead of using the cache")
    args = parser.parse_args(argv)
    try:
        r = collect(args.snapshot, args.refresh)
    except (SpeechError, fed.CollectError, snap.SnapshotError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"{r['snapshot']}: Fed-communication cutoff {r['cutoff'][:10]}; replaced {r['removed']} items")
    for member, kept in r["summary"].items():
        kinds = [e["kind"] for e in kept]
        n_pc, n_d = kinds.count("press_conference"), kinds.count("dissent_statement")
        excluded = sum(1 for x in r["log"] if x["member"] == member and x["decision"] == "excluded")
        print(f"  {member}: {len(kept) - n_pc - n_d} items + {n_d} dissent + {n_pc} press conf; "
              f"{excluded} excluded; window {r['windows'][member]}")
    for m in r["unconfigured"]:
        print(f"  NOTE: no speech source for {m} — add them to data/member-sources.json")
    import verify_snapshot
    return verify_snapshot.main([])


if __name__ == "__main__":
    sys.exit(main())
