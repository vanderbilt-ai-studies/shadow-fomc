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
CAP, WINDOW_MONTHS, DISSENT_DAYS, FLOOR = 10, 6, 365, 4
MIN_CHARS = {"dissent_statement": 500}
DEFAULT_MIN_CHARS = 1500


def _items(ctx: Context) -> List[dict]:
    return [i for i in ctx.manifest.get("items", []) if i["id"].startswith("speech:")]


def _day(item: dict) -> date:
    return date.fromisoformat(item["published_at"][:10])


def _log(ctx: Context) -> dict:
    from verify_snapshot import snap
    p = snap.REPO_ROOT / "data" / "collection-logs" / f"{ctx.name}-speeches.json"
    return json.loads(p.read_text()) if p.exists() else {}


def _window_start(cutoff: date) -> date:
    return _months_back(cutoff, WINDOW_MONTHS)


def _months_back(cutoff: date, months: int) -> date:
    # Same calendar day N months earlier (clamped to the month's end), computed independently.
    month = cutoff.month - months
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
    from verify_snapshot import snap
    notes_file = snap.REPO_ROOT / "data" / "member-notes.json"
    notes = json.loads(notes_file.read_text()).get("members", {}) if notes_file.exists() else {}
    thin = {m for m, x in notes.items() if x.get("evidence") == "thin"}
    accepted = [m for m, (n, _) in counts.items() if n == 0 and m in thin]
    none = [m for m, (n, _) in counts.items() if n == 0 and m not in thin]
    few = [f"{m.split()[-1]} {n}" for m, (n, _) in counts.items() if 0 < n < CAP]
    out = [Result("Speeches: every voter has evidence", NEEDS_YOU if none else PASS,
                  f"no speeches in the window for: {', '.join(none)}" if none
                  else f"{len(counts)} voters, {sum(n for n, _ in counts.values())} items, "
                       f"{sum(d for _, d in counts.values())} dissent statements")]
    if few:
        out.append(Result("Speeches: members with fewer than 10 in the window (hard case)", INFO, ", ".join(few)))
    if accepted:
        out.append(Result("Speeches: thin evidence accepted by the owner (D22)", INFO,
                          ", ".join(f"{m} ({counts[m][1]} dissent statements)" for m in accepted)))
    return out


def check_window_and_cap(ctx: Context) -> List[Result]:
    items = _items(ctx)
    if not items:
        return []
    cutoff = datetime.fromisoformat(ctx.manifest["cutoffs"]["fed_communication"]).date()
    start = _window_start(cutoff)
    dissent_start = date.fromisoformat(ctx.meeting["meeting_start"]) - timedelta(days=DISSENT_DAYS)
    twelve = _months_back(cutoff, 12)
    log = _log(ctx)
    extended = {m for m, w in (log.get("windows") or {}).items() if w.startswith("12 months")}
    in_six: Dict[str, int] = {}
    for i in items:
        if i["type"] in SPEECH_TYPES and _day(i) >= start:
            in_six[i.get("member")] = in_six.get(i.get("member"), 0) + 1
    problems, per_member = [], {}
    for i in items:
        d = _day(i)
        member = i.get("member")
        if i["type"] == "press_conference":
            if d < start:
                problems.append(f"{i['id']}: press conference before the 6-month window")
            continue
        if i["type"] == "dissent_statement":
            if not dissent_start <= d < cutoff + timedelta(days=1):
                problems.append(f"{i['id']}: dissent statement dated {d} outside {dissent_start}..{cutoff}")
        else:
            per_member[member] = per_member.get(member, 0) + 1
            if d < start and i.get("topic") == "economy" and d >= twelve:
                pass  # D21: economy items may reach back up to 12 months
            elif d < start:
                if member not in extended:
                    problems.append(f"{i['id']}: dated {d}, before the window start {start}, but the member's window wasn't extended")
                elif in_six.get(member, 0) >= FLOOR:
                    problems.append(f"{member}: window extended although {in_six[member]} items fall in 6 months")
                elif d < twelve:
                    problems.append(f"{i['id']}: dated {d}, before even the 12-month window start {twelve}")
    over = [f"{m}: {n}" for m, n in per_member.items() if n > CAP]
    problems += [f"more than {CAP} items — {o}" for o in over]
    out = [Result("Speeches: inside the window (6 months, or 12 if extended), at most 10 per member",
                  FAIL if problems else PASS, "; ".join(problems[:6]) or f"6-month window {start} to before {cutoff}")]
    if extended:
        out.append(Result("Speeches: windows extended to 12 months (D19)", INFO,
                          ", ".join(f"{m.split()[-1]} ({in_six.get(m, 0)} in 6 months)" for m in sorted(extended))))
    return out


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
    out.append(Result("Speeches: no video-only items included (D18)", FAIL if short else PASS,
                      ("these should have been excluded: " + "; ".join(short)) if short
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


def check_logged_exclusions(ctx: Context) -> List[Result]:
    """D18: every excluded item is logged with a reason; video-only exclusions are counted."""
    log = _log(ctx).get("log")
    if not _items(ctx):
        return []
    if log is None:
        return [Result("Speeches: collection log present", FAIL, "no data/collection-logs file for this snapshot")]
    no_reason = [x["url"] for x in log if x["decision"] == "excluded" and not x.get("reason")]
    video = [f"{x['member'].split()[-1]} {x['date']}" for x in log if "video-only" in x.get("reason", "")]
    logged = {x["url"] for x in log if x["decision"] == "included"}
    unlogged = [i["id"] for i in _items(ctx) if i["source_url"] not in logged]
    out = [Result("Speeches: every inclusion and exclusion logged with a reason", FAIL if no_reason or unlogged else PASS,
                  "; ".join((no_reason + unlogged)[:5]) or f"{len(log)} decisions logged")]
    if video:
        out.append(Result("Speeches: video-only items excluded (D18)", INFO, f"{len(video)}: " + ", ".join(video)))
    return out


def check_press_conferences(ctx: Context) -> List[Result]:
    """D19: every press conference in the window is present, checked against the Fed calendar."""
    if not _items(ctx):
        return []
    import collect_fed_records as fetcher
    page, _ = fetcher.fetch(fetcher.CALENDAR_URL)
    cutoff = datetime.fromisoformat(ctx.manifest["cutoffs"]["fed_communication"]).date()
    start = _window_start(cutoff)
    expected = sorted({f"{d[:4]}-{d[4:6]}-{d[6:]}" for d in re.findall(r"fomcpres+conf(\d{8})\.htm", page)})
    expected = [d for d in expected if start <= date.fromisoformat(d) < cutoff]
    have = {i["published_at"][:10] for i in _items(ctx) if i["type"] == "press_conference"}
    logged_out = {x["date"] for x in _log(ctx).get("log", []) if x.get("type") == "press_conference"
                  and x["decision"] == "excluded"}
    missing = [d for d in expected if d not in have and d not in logged_out]
    return [Result("Speeches: Chair's press conferences in the window included (D19)", FAIL if missing else PASS,
                   f"missing: {', '.join(missing)}" if missing else f"{len(have)} of {len(expected)} on the calendar"
                   + (f"; {len(logged_out)} logged as not a voter's" if logged_out else ""))]


def check_relevance_ranking(ctx: Context) -> List[Result]:
    """D20: no other-topic item kept while an economy item was dropped for the cap; unclear calls flagged."""
    log = _log(ctx).get("log", [])
    if not log:
        return []
    out, problems = [], []
    for member in {x["member"] for x in log}:
        mine = [x for x in log if x["member"] == member and x.get("topic")]
        kept_other = [x for x in mine if x["decision"] == "included" and x["topic"] == "other"]
        kept_non_econ = [x for x in mine if x["decision"] == "included" and x["topic"] != "economy"]
        dropped_econ = [x for x in mine if x["decision"] == "excluded" and x["topic"] == "economy"
                        and ("over the cap" in x["reason"] or "outside" in x["reason"])]
        if kept_non_econ and dropped_econ:
            problems.append(f"{member.split()[-1]}: kept {len(kept_non_econ)} non-economy while dropping "
                            f"{len(dropped_econ)} economy item(s) within 12 months (D21)")
        if len(kept_non_econ) > 2:
            problems.append(f"{member.split()[-1]}: {len(kept_non_econ)} non-economy items kept; limit is 2 (D21)")
    out.append(Result("Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21)", FAIL if problems else PASS,
                      "; ".join(problems) or "ranking consistent"))
    unclear = [f"{x['member'].split()[-1]} {x['date']} \"{x['title'][:45]}\" ({x['decision']})"
               for x in log if x.get("topic") == "unclear"
               and (x["decision"] == "included" or "over the cap" in x["reason"])]
    if unclear:
        out.append(Result("Speeches: topic unclear — your call (D20)", NEEDS_YOU,
                          "set \"call\" to economy or other in data/topic-calls.json, then rerun: " + "; ".join(unclear)))
    mix = []
    for member in sorted({x["member"] for x in log}):
        kept = [x for x in log if x["member"] == member and x["decision"] == "included" and x.get("topic")]
        n_other = sum(x["topic"] == "other" for x in kept)
        if n_other:
            mix.append(f"{member.split()[-1]} {len(kept) - n_other} economy/unclear + {n_other} other")
    if mix:
        out.append(Result("Speeches: kept items that are off-topic (filling the cap)", INFO, "; ".join(mix)))
    return out


CHECKS = [check_coverage, check_window_and_cap, check_text, check_dates_on_page, check_dissent_statements,
          check_logged_exclusions, check_press_conferences, check_relevance_ranking]
