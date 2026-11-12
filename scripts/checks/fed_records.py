"""Automated checks for Fed records collected by collect_fed_records.py (issue #2, D17).

Each check re-derives its answer from a different source or method than the collector used,
so a parsing bug shows up as a failure instead of being confirmed by itself.
"""

from __future__ import annotations

import re
from fractions import Fraction
from html.parser import HTMLParser
from typing import Dict, List, Optional

from verify_snapshot import FAIL, INFO, NEEDS_YOU, PASS, Context, Result

NUMBER_WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen twenty".split())}


def _vote_records(ctx: Context) -> List[dict]:
    return sorted((ctx.json(i) for i in ctx.items("vote_record", "fed:")), key=lambda v: v["meeting"])


def _roster(ctx: Context) -> Optional[dict]:
    items = ctx.items("roster", "fed:")
    return ctx.json(items[0]) if items else None


# ---------------------------------------------------------------- votes and dissenters

def check_votes(ctx: Context) -> List[Result]:
    records = _vote_records(ctx)
    if not records:
        return []
    problems, unlabeled = [], []
    for v in records:
        if v["vote_against"] != len(v["dissents"]):
            problems.append(f"{v['meeting']}: {v['vote_against']} against but {len(v['dissents'])} dissenters")
        if v.get("voting_for") is not None and len(v["voting_for"]) != v["vote_for"]:
            problems.append(f"{v['meeting']}: {v['vote_for']} for but {len(v['voting_for'])} named")
        for d in v["dissents"]:
            if "unclassified" in (d.get("type"), d.get("lean")) or "type" not in d:
                unlabeled.append(f"{v['meeting']} {d['name']}: \"{d['reason'][:90]}\"")
    out = [Result("Vote counts add up", FAIL if problems else PASS,
                  "; ".join(problems) or f"{len(records)} meetings, "
                  f"{sum(len(v['dissents']) for v in records)} dissents")]
    if unlabeled:
        out.append(Result("Dissent type and lean labeled", NEEDS_YOU, "label these: " + "; ".join(unlabeled)))
    else:
        out.append(Result("Dissent type and lean labeled", PASS, "every dissent has type (rate/guidance) and lean"))
    return out


def check_dissenters_in_roster(ctx: Context) -> List[Result]:
    records, roster = _vote_records(ctx), _roster(ctx)
    if not records or not roster:
        return []
    voters = set(roster["voters"])
    latest = records[-1]
    missing = [d["name"] for d in latest["dissents"] if d["name"] not in voters]
    out = [Result(f"Previous meeting's dissenters ({latest['meeting']}) are in the roster",
                  FAIL if missing else PASS,
                  f"not in roster: {', '.join(missing)}" if missing
                  else (", ".join(d["name"] for d in latest["dissents"]) or "no dissents"))]
    gone = sorted({d["name"] for v in records[:-1] for d in v["dissents"] if d["name"] not in voters})
    if gone:
        out.append(Result("Earlier dissenters who no longer vote", INFO, ", ".join(gone)))
    return out


def check_roster(ctx: Context) -> List[Result]:
    roster = _roster(ctx)
    if roster is None:
        return [Result("Roster present", FAIL, "no roster item")] if ctx.items("statement", "fed:") else []
    voters, chair = roster["voters"], roster.get("chair")
    ok = len(voters) == 12 and len(set(voters)) == 12 and chair in voters
    out = [Result("Roster has 12 voters including the Chair", PASS if ok else FAIL,
                  f"{len(set(voters))} voters; Chair: {chair or 'not identified'}; from {roster['source']}")]
    for note in roster.get("notes", []):
        standing = note.startswith("Roster is the previous meeting's voters")
        out.append(Result("Roster note", INFO if standing else NEEDS_YOU, note))
    return out


# ---------------------------------------------------------------- SEP

def expected_participants(note: str, horizons: List[str]) -> Optional[Dict[str, int]]:
    """From 'Eighteen participants submitted ...; one of these 18 participants did not submit
    projections for 2028 and 2029.' -> {'2026': 18, '2027': 18, '2028': 17, '2029': 17, 'Longer run': 18}."""
    m = re.match(r"([A-Z][a-z]+(?:-[a-z]+)?) participants submitted", note)
    if not m or m.group(1).lower() not in NUMBER_WORDS:
        return None
    base = NUMBER_WORDS[m.group(1).lower()]
    expected = {h: base for h in horizons}
    for k, what in re.findall(r"(\w+) of these \d+ participants did not submit ([^;.]*)", note):
        k = NUMBER_WORDS.get(k.lower(), int(k) if k.isdigit() else 0)
        years = re.findall(r"\d{4}", what)
        for h in horizons:
            if h in years or (h.lower().startswith("longer") and re.search(r"longer[- ]run", what)):
                expected[h] -= k
    return expected


def recomputed_median(dots: Dict[str, int]) -> Optional[Fraction]:
    values = sorted(Fraction(m) for m, n in dots.items() for _ in range(n))
    if not values:
        return None
    mid = len(values) // 2
    return values[mid] if len(values) % 2 else (values[mid - 1] + values[mid]) / 2


def check_sep(ctx: Context) -> List[Result]:
    items = ctx.items("sep", "fed:")
    if not items:
        return []
    sep = ctx.json(items[0])
    out = []
    note = sep.get("participants_note")
    expected = expected_participants(note, list(sep["dots"])) if note else None
    if expected is None:
        out.append(Result(f"SEP {sep['meeting']} dot counts match participant count", NEEDS_YOU,
                          f"couldn't read the page's participant sentence: {note!r}"))
    else:
        actual = {h: sum(c.values()) for h, c in sep["dots"].items()}
        bad = {h: (actual[h], expected[h]) for h in actual if actual[h] != expected[h]}
        out.append(Result(f"SEP {sep['meeting']} dot counts match participant count", FAIL if bad else PASS,
                          f"dots vs. stated: {bad}" if bad else
                          ", ".join(f"{h}: {n}" for h, n in actual.items()) + f" — \"{note[:110]}\""))
    table = sep["variables"][sep["fed_funds_variable"]]["median"]
    mismatches, compared = [], 0
    for h, dots in sep["dots"].items():
        if not table.get(h):
            continue
        med = recomputed_median(dots)
        compared += 1
        if med is None or abs(float(med) - float(table[h])) > 0.05 + 1e-9:
            mismatches.append(f"{h}: dots give {float(med) if med is not None else None}, Table 1 says {table[h]}")
    out.append(Result(f"SEP {sep['meeting']} medians recomputed from dots match Table 1",
                      FAIL if mismatches or not compared else PASS,
                      "; ".join(mismatches) or f"{compared} horizons agree"))
    return out


# ---------------------------------------------------------------- statement text

class _Paragraphs(HTMLParser):
    """Second, independent extraction: the text of <p> elements inside the article element."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_article, self.depth, self.current, self.paragraphs = False, 0, None, []

    def handle_starttag(self, tag, attrs):
        if dict(attrs).get("id") == "article":
            self.in_article = True
        if self.in_article and tag == "p":
            self.current = []

    def handle_endtag(self, tag):
        if tag == "p" and self.current is not None:
            self.paragraphs.append(" ".join("".join(self.current).split()))
            self.current = None

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data.replace("\xa0", " "))


def independent_statement(page: str) -> List[str]:
    parser = _Paragraphs()
    parser.feed(page)
    out = []
    for p in parser.paragraphs:
        if p.startswith("For media inquiries"):
            break
        if not p or re.match(r"^([A-Z][a-z]+ \d{1,2}, \d{4}|For release at.*|Share)$", p):
            continue
        out.append(p)
    return out


def check_statement_text(ctx: Context) -> List[Result]:
    import collect_fed_records as collector  # uses the same page cache; fetches if missing
    out = []
    for item in ctx.items("statement", "fed:"):
        stored = [" ".join(p.split()) for p in ctx.text(item).split("\n\n") if p.strip()]
        page, _ = collector.fetch(item["source_url"])
        fed = independent_statement(page)
        label = f"Statement {item['id'].split('statement-')[-1]} matches the Fed's page (independent extraction)"
        if stored == fed:
            out.append(Result(label, PASS, f"{len(fed)} paragraphs identical"))
        else:
            first = next((i for i, (a, b) in enumerate(zip(stored, fed)) if a != b), min(len(stored), len(fed)))
            out.append(Result(label, FAIL, f"{len(stored)} stored vs {len(fed)} on page; first difference at "
                              f"paragraph {first + 1}: stored {stored[first][:80] if first < len(stored) else None!r} "
                              f"vs page {fed[first][:80] if first < len(fed) else None!r}"))
    return out


CHECKS = [check_votes, check_dissenters_in_roster, check_roster, check_sep, check_statement_text]
