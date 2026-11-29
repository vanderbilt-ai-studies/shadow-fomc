"""Automated checks for economic data collected by collect_econ_data.py (issue #4, D8, D17).

Re-derives answers independently: the latest value is checked against ALFRED's full revision
history for that observation, derived figures are recomputed from the raw observations, and
dates are compared with the snapshot's own cutoff.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from typing import List

from verify_snapshot import FAIL, INFO, NEEDS_YOU, PASS, Context, Result

EXPECTED = ["UNRATE", "PAYEMS", "CPIAUCSL", "CPILFESL", "PCEPI", "PCEPILFE", "GDPC1", "CES0500000003", "DGS10"]
MAX_AGE_DAYS = {"m": 75, "q": 215, "d": 7}  # quarterly: Q3 GDP isn't out until late October  # how stale the latest observation may be at the as-of date
FREQ = {"GDPC1": "q", "DGS10": "d"}


def _records(ctx: Context) -> dict:
    return {i["id"].split(":", 1)[1]: ctx.json(i) for i in ctx.items("economic_data", "econ:")}


def check_series_present(ctx: Context) -> List[Result]:
    recs = _records(ctx)
    if not recs:
        return []
    missing = [s for s in EXPECTED if s not in recs]
    return [Result("Economic data: every agreed series present (D8)", FAIL if missing else PASS,
                   f"missing: {', '.join(missing)}" if missing else f"{len(recs)} series")]


def check_dates(ctx: Context) -> List[Result]:
    recs = _records(ctx)
    if not recs:
        return []
    cutoff = datetime.fromisoformat(ctx.manifest["cutoffs"]["data"])
    last_day = (cutoff - timedelta(seconds=1)).date()
    problems, stale, provisional = [], [], []
    for sid, r in recs.items():
        as_of, vintage = date.fromisoformat(r["as_of"]), date.fromisoformat(r["vintage_date"])
        if as_of > last_day or vintage > as_of:
            problems.append(f"{sid}: as of {as_of}, vintage {vintage}, data cutoff {cutoff.date()}")
        if r["observations"] and any(o["date"] > r["as_of"] for o in r["observations"]):
            problems.append(f"{sid}: has an observation dated after its as-of date")
        age = (as_of - date.fromisoformat(r["latest"]["date"])).days
        if age > MAX_AGE_DAYS[FREQ.get(sid, "m")] + (31 if FREQ.get(sid, "m") == "m" else 0):
            stale.append(f"{sid} latest {r['latest']['date']} ({age} days before as-of)")
        if r.get("provisional"):
            provisional.append(sid)
    out = [Result("Economic data: as-of and vintage dates before the data cutoff", FAIL if problems else PASS,
                  "; ".join(problems) or f"as of {sorted({r['as_of'] for r in recs.values()})[0]}")]
    if stale:
        out.append(Result("Economic data: latest observation is recent", NEEDS_YOU, "; ".join(stale)))
    if provisional:
        target = next(iter(recs.values()))["target_as_of"]
        out.append(Result("Economic data: provisional — as-of date still in the future", NEEDS_YOU,
                          f"collected with today's data; rerun collect_econ_data.py on or after {target}"))
    return out


def _months_earlier(d: str, n: int) -> str:
    # Independent of the collector: plain calendar arithmetic on YYYY-MM-DD strings.
    y, m = int(d[:4]), int(d[5:7]) - n
    while m < 1:
        y, m = y - 1, m + 12
    return f"{y:04d}-{m:02d}-{d[8:10]}"


def check_derived(ctx: Context) -> List[Result]:
    recs = _records(ctx)
    if not recs:
        return []
    problems, gaps = [], []
    for sid, r in recs.items():
        raw = {o["date"]: float(o["value"]) for o in r["observations"]}
        dates = sorted(raw)
        step = 3 if FREQ.get(sid) == "q" else 1
        missing = [d for a, b in zip(dates, dates[1:]) for d in [b] if FREQ.get(sid) != "d"
                   and _months_earlier(b, step) != a]
        if missing:
            gaps.append(f"{sid}: no observation before {', '.join(missing[:3])}")
        if not r.get("derived"):
            continue
        for d in r["derived"]["values"]:
            n = 12 if sid in ("CPIAUCSL", "CPILFESL", "PCEPI", "PCEPILFE", "CES0500000003") else (3 if sid == "GDPC1" else 1)
            prev = raw.get(_months_earlier(d["date"], n))
            if prev is None:
                problems.append(f"{sid} {d['date']}: derived value has no observation {n} months earlier")
                continue
            if sid == "PAYEMS":
                expect = raw[d["date"]] - prev
            elif sid == "GDPC1":
                expect = 100 * ((raw[d["date"]] / prev) ** 4 - 1)
            else:
                expect = 100 * (raw[d["date"]] / prev - 1)
            if abs(expect - d["value"]) > 0.051:
                problems.append(f"{sid} {d['date']}: stored {d['value']}, recomputed {expect:.2f}")
    out = [Result("Economic data: derived figures recompute from raw values (matched by calendar date)",
                  FAIL if problems else PASS, "; ".join(problems[:5]) or "every derived value agrees")]
    if gaps:
        out.append(Result("Economic data: missing observations in a series", INFO, "; ".join(gaps)))
    return out


def check_vintage_in_effect(ctx: Context) -> List[Result]:
    """The latest value must be the one in effect on the as-of date. Checked against ALFRED's full
    revision history for that observation (a different query from the collector's)."""
    recs = _records(ctx)
    if not recs:
        return []
    import collect_econ_data as econ
    problems, later_estimates, revised_since = [], [], []
    for sid, r in recs.items():
        if FREQ.get(sid) == "d":
            continue  # daily market yields aren't revised, and ALFRED refuses full-history queries for them
        latest = r["latest"]
        # Always refetch: the open-ended history (realtime_end 9999) grows with each release, so a cached
        # copy from before a revision would wrongly call the later, correct vintage a mismatch.
        versions = econ.fred("series/observations", True, series_id=sid, realtime_start="1776-07-04",
                             realtime_end="9999-12-31", observation_start=latest["date"],
                             observation_end=latest["date"])["observations"]
        versions = [v for v in versions if v["value"] not in (".", "")]
        if not versions:
            problems.append(f"{sid} {latest['date']}: no revision history found")
            continue
        first = min(versions, key=lambda v: v["realtime_start"])
        in_effect = [v for v in versions if v["realtime_start"] <= r["as_of"] <= v["realtime_end"]]
        if first["realtime_start"] > r["as_of"]:
            problems.append(f"{sid} {latest['date']}: first released {first['realtime_start']}, after as-of {r['as_of']}")
        elif not in_effect or in_effect[0]["value"] != latest["value"]:
            problems.append(f"{sid} {latest['date']}: snapshot {latest['value']} vs in effect on {r['as_of']}: "
                            f"{in_effect[0]['value'] if in_effect else 'none'}")
        if latest["value"] != first["value"]:
            later_estimates.append(f"{sid} {latest['date']} (first release {first['value']}, as-of value {latest['value']})")
        newest = max(versions, key=lambda v: v["realtime_start"])
        if newest["value"] != latest["value"]:
            revised_since.append(f"{sid} {latest['date']}: {latest['value']} then, {newest['value']} now")
    out = [Result("Economic data: latest values are the vintage in effect on the as-of date",
                  FAIL if problems else PASS, "; ".join(problems) or "all match ALFRED's revision history (DGS10 skipped: not revised)")]
    if later_estimates:
        out.append(Result("Economic data: latest values that are later estimates, not first releases", INFO,
                          "; ".join(later_estimates)))
    if revised_since:
        out.append(Result("Economic data: values revised since (shows the snapshot isn't today's data)", INFO,
                          "; ".join(revised_since)))
    return out


CHECKS = [check_series_present, check_dates, check_derived, check_vintage_in_effect]
