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


# ---------------------------------------------------------------- selection

def published_date(e: dict) -> date:
    return date.fromisoformat(e["published"][:10])


def select(entries: List[dict], cutoff: datetime, meeting_start: date) -> Dict[str, List[dict]]:
    """Per member: the 10 most recent non-dissent items in the window, plus dissent statements."""
    window_start = months_before(cutoff.date(), WINDOW_MONTHS)
    dissent_start = meeting_start - timedelta(days=DISSENT_HISTORY_DAYS)
    chosen: Dict[str, List[dict]] = {}
    for e in sorted(entries, key=lambda e: e["published"], reverse=True):
        if snap.parse_published(e["published"]) >= cutoff:
            continue
        d = published_date(e)
        if e["kind"] == "dissent_statement":
            if d >= dissent_start:
                chosen.setdefault(e["member"], []).append(e)
        elif d >= window_start:
            chosen.setdefault(e["member"], []).append(e)
    return chosen


def limit_with_pages(candidates: List[dict], fetch_text: Callable[[dict], Optional[dict]]) -> List[dict]:
    """Keep all dissent statements and the first 10 others whose page loads and names the member."""
    kept, others = [], 0
    for e in candidates:
        if e["kind"] != "dissent_statement" and others >= MAX_PER_MEMBER:
            continue
        text = fetch_text(e)
        if text is None:
            continue
        e["text"] = text
        kept.append(e)
        if e["kind"] != "dissent_statement":
            others += 1
    return kept


# ---------------------------------------------------------------- collect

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

    skipped: List[str] = []

    def fetch_text(e: dict) -> Optional[dict]:
        try:
            page, retrieved = fed.fetch(e["url"], refresh)
        except fed.CollectError as err:
            skipped.append(f"{e['member']}: {e['url']} ({err})")
            return None
        host = re.match(r"https?://([^/]+)", e["url"]).group(1)
        text = extract_text(page, CONTAINER.get(host))
        body = " ".join(text["paragraphs"])
        if surname(e["member"]) not in body and surname(e["member"]) not in page:
            skipped.append(f"{e['member']}: {e['url']} (page doesn't name the member)")
            return None
        return {**text, "retrieved_at": retrieved}

    selected = select(entries, cutoff, date.fromisoformat(meeting["meeting_start"]))
    removed = remove_own_items(d)
    summary = {}
    for member in voters:
        kept = limit_with_pages(selected.get(member, []), fetch_text)
        summary[member] = kept
        for e in kept:
            text = e["text"]
            title = e["title"] or text["title"] or e["url"]
            slug = re.sub(r"[^a-z0-9]+", "-", e["url"].rstrip("/").rsplit("/", 1)[-1].lower()).strip("-")[:60]
            day = e["published"][:10]
            header = "\n".join([f"# {title}", "", f"- Member: {member}", f"- Date: {e['published']}",
                                f"- Venue: {e['venue'] or 'see source'}", f"- Type: {e['kind']}",
                                f"- Source: {e['url']}"])
            body = "\n\n".join([header] + text["paragraphs"]) + "\n"
            snap.add_item(d, meeting, {
                "id": f"{PREFIX}{member_slug(member)}:{day}:{slug}", "type": e["kind"], "title": title,
                "source_url": e["url"], "published_at": e["published"], "retrieved_at": text["retrieved_at"],
                "path": f"items/speeches/{member_slug(member)}/{day}-{slug}.md", "member": member,
            }, body.encode())
    errors = snap.validate(d, meeting)
    if errors:
        raise SpeechError("snapshot failed validation:\n  " + "\n  ".join(errors))
    return {"snapshot": name, "removed": removed, "summary": summary, "unconfigured": unconfigured,
            "skipped": skipped, "window_start": months_before(cutoff.date(), WINDOW_MONTHS).isoformat(),
            "cutoff": cutoff.isoformat()}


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
    print(f"{r['snapshot']}: window {r['window_start']} to before {r['cutoff'][:10]}; replaced {r['removed']} items")
    for member, kept in r["summary"].items():
        n_d = sum(e["kind"] == "dissent_statement" for e in kept)
        print(f"  {member}: {len(kept) - n_d} items + {n_d} dissent statements")
    for m in r["unconfigured"]:
        print(f"  NOTE: no speech source for {m} — add them to data/member-sources.json")
    for s in r["skipped"]:
        print(f"  SKIPPED: {s}")
    import verify_snapshot
    return verify_snapshot.main([])


if __name__ == "__main__":
    sys.exit(main())
