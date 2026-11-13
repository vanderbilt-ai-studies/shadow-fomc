"""Automated checks for speeches collected by collect_speeches.py (issue #3, D7, D17).

The window, cap, and dates are recomputed here rather than read from the collector, and the
listed date is confirmed against the item's own page.
"""

from __future__ import annotations

import json
import re
from datetime import date, datetime, timedelta
from typing import Dict, List

from verify_snapshot import FAIL, INFO, NEEDS_YOU, PASS, Context, Result

SPEECH_TYPES = ("speech", "testimony", "interview", "essay")
CAP, WINDOW_MONTHS, DISSENT_DAYS = 10, 6, 365
MIN_CHARS = {"dissent_statement": 500}
DEFAULT_MIN_CHARS = 1500


def _items(ctx: Context) -> List[dict]:
    return [i for i in ctx.manifest.get("items", []) if i["id"].startswith("speech:")]


def _day(item: dict) -> date:
    return date.fromisoformat(item["published_at"][:10])


def _window_start(cutoff: date) -> date:
    # Same calendar day six months earlier (clamped to the month's end), computed independently.
    month = cutoff.month - WINDOW_MONTHS
    year = cutoff.year + (month - 1) // 12
    month = (month - 1) % 12 + 1
    for day in range(cutoff.day, 0, -1):
        try:
            return date(year, month, day)
        except ValueError:
            continue
    raise ValueError(cutoff)


def _body(ctx: Context, item: dict) -> str:
    text = ctx.text(item)
    parts = text.split("\n\n", 1)
    return parts[1] if len(parts) > 1 else ""


def _voters(ctx: Context) -> List[str]:
    r = [i for i in ctx.manifest.get("items", []) if i["type"] == "roster"]
    return ctx.json(r[0])["voters"] if r else []


def check_coverage(ctx: Context) -> List[Result]:
    items = _items(ctx)
    if not items:
        return []
    counts: Dict[str, List[int]] = {v: [0, 0] for v in _voters(ctx)}
    for i in items:
        counts.setdefault(i.get("member", "?"), [0, 0])[1 if i["type"] == "dissent_statement" else 0] += 1
    none = [m for m, (n, _) in counts.items() if n == 0]
    thin = [f"{m.split()[-1]} {n}" for m, (n, _) in counts.items() if 0 < n < CAP]
    out = [Result("Speeches: every voter has evidence", NEEDS_YOU if none else PASS,
                  f"no speeches in the window for: {', '.join(none)}" if none
                  else f"{len(counts)} voters, {sum(n for n, _ in counts.values())} items, "
                       f"{sum(d for _, d in counts.values())} dissent statements")]
    if thin:
        out.append(Result("Speeches: members with fewer than 10 in the window (hard case)", INFO, ", ".join(thin)))
    return out


def check_window_and_cap(ctx: Context) -> List[Result]:
    items = _items(ctx)
    if not items:
        return []
    cutoff = datetime.fromisoformat(ctx.manifest["cutoffs"]["fed_communication"]).date()
    start = _window_start(cutoff)
    dissent_start = date.fromisoformat(ctx.meeting["meeting_start"]) - timedelta(days=DISSENT_DAYS)
    problems, per_member = [], {}
    for i in items:
        d = _day(i)
        if i["type"] == "dissent_statement":
            if not dissent_start <= d < cutoff + timedelta(days=1):
                problems.append(f"{i['id']}: dissent statement dated {d} outside {dissent_start}..{cutoff}")
        else:
            per_member[i.get("member")] = per_member.get(i.get("member"), 0) + 1
            if d < start:
                problems.append(f"{i['id']}: dated {d}, before the window start {start}")
    over = [f"{m}: {n}" for m, n in per_member.items() if n > CAP]
    problems += [f"more than {CAP} items — {o}" for o in over]
    return [Result("Speeches: inside the 6-month window, at most 10 per member", FAIL if problems else PASS,
                   "; ".join(problems[:6]) or f"window {start} to before {cutoff}")]


def check_text(ctx: Context) -> List[Result]:
    items = _items(ctx)
    if not items:
        return []
    short, unnamed = [], []
    for i in items:
        body = _body(ctx, i)
        member = i.get("member", "")
        if member and member.split()[-1] not in body and member.split()[-1] not in i.get("title", ""):
            unnamed.append(i["id"])
        if len(body) < MIN_CHARS.get(i["type"], DEFAULT_MIN_CHARS):
            short.append(f"{member.split()[-1]} {_day(i)} \"{i['title'][:50]}\" ({len(body)} chars)")
    out = []
    if unnamed:
        out.append(Result("Speeches: each text names its member", FAIL, ", ".join(unnamed[:6])))
    out.append(Result("Speeches: text present (not video-only)", NEEDS_YOU if short else PASS,
                      ("little or no text — likely video-only; keep or drop? " + "; ".join(short)) if short
                      else f"{len(items)} items have text"))
    return out


DATE_FORMATS = ("%B %-d, %Y", "%b. %-d, %Y", "%b %-d, %Y", "%m.%d.%Y", "%Y-%m-%d", "%-m/%-d/%Y", "%-d %B %Y")


def check_dates_on_page(ctx: Context) -> List[Result]:
    import collect_fed_records as fetcher  # shared cache
    items = _items(ctx)
    if not items:
        return []
    missing = []
    for i in items:
        try:
            page, _ = fetcher.fetch(i["source_url"])
        except Exception as e:  # report, don't pass
            missing.append(f"{i['id']} (page unavailable: {e})")
            continue
        d = _day(i)
        text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page))
        if not any(d.strftime(f) in text for f in DATE_FORMATS) and d.strftime("%Y%m%d") not in page \
                and d.strftime("%y%m%d") not in i["source_url"]:
            missing.append(f"{i.get('member', '').split()[-1]} {d} {i['source_url']}")
    return [Result("Speeches: listed date appears on the item's page", NEEDS_YOU if missing else PASS,
                   ("check these dates: " + "; ".join(missing[:8])) if missing else f"{len(items)} dates confirmed")]


def check_dissent_statements(ctx: Context) -> List[Result]:
    items = _items(ctx)
    if not items:
        return []
    voters = set(_voters(ctx))
    have = {(i.get("member"), _day(i)) for i in items if i["type"] == "dissent_statement"}
    missing = []
    for v in (ctx.json(x) for x in ctx.manifest["items"] if x["type"] == "vote_record"):
        meeting = date.fromisoformat(v["meeting"])
        for d in v["dissents"]:
            if d["name"] in voters and not any(m == d["name"] and meeting <= day <= meeting + timedelta(days=10)
                                               for m, day in have):
                missing.append(f"{d['name'].split()[-1]} ({v['meeting']})")
    return [Result("Speeches: published dissent statements found for current voters' dissents", INFO,
                   ("none published or found for: " + ", ".join(missing)) if missing else "all found")]


CHECKS = [check_coverage, check_window_and_cap, check_text, check_dates_on_page, check_dissent_statements]
