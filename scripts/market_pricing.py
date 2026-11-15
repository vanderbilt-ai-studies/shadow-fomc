#!/usr/bin/env python3
"""Market pricing record (D2, AC10, issue #11): template check and validator for data/market-pricing.csv.

Usage:
    python3 scripts/market_pricing.py validate [<csv>]      # default data/market-pricing.csv
    python3 scripts/market_pricing.py show <meeting-end>    # latest as-of pricing for a meeting

One row per outcome. Columns:
    meeting       decision day, YYYY-MM-DD; must be a meeting_end in data/meetings.json
    as_of_date    the date the probabilities reflect (WIRP: the day before the meeting), YYYY-MM-DD
    outcome       lower_50 | lower_25 | hold | raise_25 | raise_50
    probability   percent, 0-100; each (meeting, as_of_date, source) group must sum to 100 +/- 2
    source_type   WIRP | news_article
    source        WIRP: "Bloomberg WIRP"; news_article: publication name (and article title)
    source_date   publication date of the source (WIRP: the date it was read), YYYY-MM-DD
    source_url    required for news_article; optional for WIRP
    notes         optional

Rules: every row has a source, source_date and as_of_date (AC10); as_of_date and source_date are
before the decision day (no pricing from after the meeting starts deciding); no duplicate outcome
within a group; probabilities only (no Bloomberg screenshots or exports in the repo).
"""

from __future__ import annotations

import csv
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

CSV_PATH = snap.REPO_ROOT / "data" / "market-pricing.csv"
COLUMNS = ["meeting", "as_of_date", "outcome", "probability", "source_type", "source", "source_date", "source_url", "notes"]
REQUIRED = ["meeting", "as_of_date", "outcome", "probability", "source_type", "source", "source_date"]
OUTCOMES = ("lower_50", "lower_25", "hold", "raise_25", "raise_50")  # same keys as check_member_output.PROPOSALS
SOURCE_TYPES = ("WIRP", "news_article")
SUM_TOLERANCE = 2.0
FORBIDDEN_EXT = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".pdf", ".xls", ".xlsx", ".xlsm"}
SKIP_DIRS = {".git", ".cache", "node_modules"}


def parse_date(s: str) -> Optional[date]:
    try:
        return date.fromisoformat(s.strip())
    except (ValueError, AttributeError):
        return None


def meeting_ends() -> Dict[str, str]:
    return {m["meeting_end"]: m["meeting_start"] for m in snap.load_meetings().values()}


def read_rows(path: Path) -> tuple:
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def validate(path: Path = CSV_PATH, repo_root: Path = snap.REPO_ROOT) -> List[str]:
    if not path.exists():
        return [f"{path} does not exist"]
    header, rows = read_rows(path)
    errors = []
    if header != COLUMNS:
        errors.append(f"header must be exactly: {','.join(COLUMNS)} (got {','.join(header)})")
        return errors
    ends = meeting_ends()
    groups: Dict[tuple, List[tuple]] = {}
    for i, r in enumerate(rows, start=2):  # line 1 is the header
        r = {k: (v or "").strip() for k, v in r.items() if k is not None}
        where = f"line {i}"
        missing = [c for c in REQUIRED if not r.get(c)]
        if missing:
            errors.append(f"{where}: missing {', '.join(missing)}")
        m, asof, sdate = r.get("meeting", ""), parse_date(r.get("as_of_date", "")), parse_date(r.get("source_date", ""))
        dec = parse_date(m)
        if m and m not in ends:
            errors.append(f"{where}: meeting {m!r} is not a meeting_end in data/meetings.json")
        if r.get("as_of_date") and asof is None:
            errors.append(f"{where}: as_of_date {r['as_of_date']!r} is not YYYY-MM-DD")
        if r.get("source_date") and sdate is None:
            errors.append(f"{where}: source_date {r['source_date']!r} is not YYYY-MM-DD")
        if dec and asof and asof >= dec:
            errors.append(f"{where}: as_of_date {asof} is not before the decision day {dec}")
        if dec and sdate and sdate >= dec:
            errors.append(f"{where}: source_date {sdate} is not before the decision day {dec}")
        if r.get("outcome") and r["outcome"] not in OUTCOMES:
            errors.append(f"{where}: outcome {r['outcome']!r} must be one of {', '.join(OUTCOMES)}")
        prob = None
        if r.get("probability"):
            try:
                prob = float(r["probability"])
                if not 0 <= prob <= 100:
                    errors.append(f"{where}: probability {prob} must be between 0 and 100 (percent)")
            except ValueError:
                errors.append(f"{where}: probability {r['probability']!r} is not a number")
        st = r.get("source_type")
        if st and st not in SOURCE_TYPES:
            errors.append(f"{where}: source_type {st!r} must be one of {', '.join(SOURCE_TYPES)}")
        if st == "news_article" and not r.get("source_url"):
            errors.append(f"{where}: a news_article row needs source_url")
        if st == "news_article" and r.get("source_url") and not r["source_url"].startswith(("http://", "https://")):
            errors.append(f"{where}: source_url must be an http(s) URL")
        groups.setdefault((m, r.get("as_of_date", ""), r.get("source", "")), []).append((where, r.get("outcome"), prob))
    for (m, asof, src), items in groups.items():
        outs = [o for _, o, _ in items if o]
        dups = sorted({o for o in outs if outs.count(o) > 1})
        if dups:
            errors.append(f"{m} as of {asof} ({src}): duplicate outcome(s) {', '.join(dups)}")
        probs = [p for _, _, p in items if p is not None]
        if probs and abs(sum(probs) - 100) > SUM_TOLERANCE:
            errors.append(f"{m} as of {asof} ({src}): probabilities sum to {round(sum(probs), 2)}, not about 100")
    errors += forbidden_files(repo_root)
    return errors


def forbidden_files(repo_root: Path) -> List[str]:
    """No Bloomberg screenshots or exports: any image/PDF/spreadsheet named for Bloomberg or WIRP fails."""
    bad = []
    for p in repo_root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts) or not p.is_file():
            continue
        name = p.name.lower()
        if p.suffix.lower() in FORBIDDEN_EXT and ("bloomberg" in name or "wirp" in name):
            bad.append(f"Bloomberg screenshot/export not allowed in the repo: {p.relative_to(repo_root)}")
    return bad


def last_data_day(snapshot_name: str) -> date:
    """The last calendar day (ET) whose data a snapshot may contain: the day before its exclusive data cutoff."""
    cut = snap.compute_cutoffs(snap.load_meetings()[snapshot_name]).data
    return (cut - timedelta(seconds=1)).date()


def latest(meeting: str, path: Path = CSV_PATH, as_of_max: Optional[date] = None) -> Optional[dict]:
    """The latest as-of pricing for a meeting, optionally only rows as of `as_of_max` or earlier
    (WIRP preferred over news articles on the same date). `stale_days` counts days before `as_of_max`."""
    if not path.exists():
        return None
    _, rows = read_rows(path)
    rows = [r for r in rows if r.get("meeting") == meeting
            and (as_of_max is None or (parse_date(r.get("as_of_date", "")) or date.max) <= as_of_max)]
    if not rows:
        return None
    rank = lambda r: (r["as_of_date"], r["source_type"] == "WIRP")  # noqa: E731
    best = max(rows, key=rank)
    grp = [r for r in rows if rank(r) == rank(best) and r["source"] == best["source"]]
    probs = {r["outcome"]: float(r["probability"]) for r in grp}
    asof = parse_date(best["as_of_date"])
    return {"meeting": meeting, "as_of_date": best["as_of_date"], "source_type": best["source_type"],
            "source": best["source"], "source_date": best["source_date"], "source_url": best.get("source_url", ""),
            "notes": best.get("notes", ""), "probabilities": probs, "most_likely": max(probs, key=probs.get),
            "stale_days": (as_of_max - asof).days if (as_of_max and asof) else None}


def for_snapshot(snapshot_name: str, path: Path = CSV_PATH) -> Optional[dict]:
    """Pricing for a snapshot's meeting as of its data cutoff (D36)."""
    meeting = snap.load_meetings()[snapshot_name]["meeting_end"]
    return latest(meeting, path, as_of_max=last_data_day(snapshot_name))


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] not in ("validate", "show"):
        print(__doc__)
        sys.exit(2)
    if args[0] == "validate":
        p = Path(args[1]) if len(args) > 1 else CSV_PATH
        errs = validate(p)
        if errs:
            print(f"market pricing INVALID ({p}):\n  " + "\n  ".join(errs))
            sys.exit(1)
        _, rows = read_rows(p)
        n_meetings = len({r["meeting"] for r in rows})
        print(f"market pricing OK: {p} ({len(rows)} rows, {n_meetings} meetings)"
              + ("" if rows else " — template only; the owner enters the numbers"))
    else:
        if len(args) < 2:
            print(__doc__)
            sys.exit(2)
        print(latest(args[1]) or f"no pricing recorded for {args[1]}")
