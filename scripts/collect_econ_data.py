#!/usr/bin/env python3
"""Collect economic data as first known before each meeting (issue #4, SPEC D8).

For a snapshot, fetches each agreed series from ALFRED (FRED's archive of past vintages) as it
stood on the last day before the data cutoff, so backtests see the numbers the committee saw,
not today's revisions. Stores raw observations plus simple derived figures (12-month inflation,
monthly payroll change, annualized GDP growth), each labeled with how it was computed.

If that as-of date is still in the future, the snapshot uses today's data and is marked
provisional; rerun on or after the as-of date.

The FRED API key comes from FRED_API_KEY or the repo's .env (scripts/secrets_env.py). It is never
written to disk, logs, or output.

Usage:
    python3 scripts/collect_econ_data.py <snapshot> [--refresh]
Rerunning replaces this script's items only (ids starting "econ:"). Ends by running
scripts/verify_snapshot.py (D17).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time as time_mod
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import secrets_env  # noqa: E402
import snapshot as snap  # noqa: E402

PREFIX = "econ:"
API = "https://api.stlouisfed.org/fred/"
CACHE = snap.REPO_ROOT / "data" / ".cache" / "fred"
HISTORY_YEARS = 3

# D8. derive: how a headline figure is computed from the raw observations.
SERIES = {
    "UNRATE": {"name": "Unemployment rate", "derive": None},
    "PAYEMS": {"name": "Nonfarm payrolls", "derive": "monthly_change"},
    "CPIAUCSL": {"name": "CPI inflation", "derive": "pct_change_12"},
    "CPILFESL": {"name": "Core CPI inflation", "derive": "pct_change_12"},
    "PCEPI": {"name": "PCE inflation", "derive": "pct_change_12"},
    "PCEPILFE": {"name": "Core PCE inflation", "derive": "pct_change_12"},
    "GDPC1": {"name": "Real GDP", "derive": "annualized_qoq"},
    "CES0500000003": {"name": "Average hourly earnings", "derive": "pct_change_12"},
    "DGS10": {"name": "10-year Treasury yield", "derive": None},
}


class EconError(Exception):
    pass


_last = [0.0]


def fred(path: str, refresh: bool = False, **params) -> dict:
    """Call the FRED/ALFRED API. Cached by the request *without* the key; errors are redacted."""
    CACHE.mkdir(parents=True, exist_ok=True)
    keyless = path + "?" + urllib.parse.urlencode(sorted(params.items()))
    cache = CACHE / (hashlib.sha256(keyless.encode()).hexdigest()[:24] + ".json")
    if cache.exists() and not refresh:
        return json.loads(cache.read_text())
    key = secrets_env.fred_api_key()
    url = API + path + "?" + urllib.parse.urlencode({**params, "api_key": key, "file_type": "json"})
    wait = 0.6 - (time_mod.time() - _last[0])
    if wait > 0:
        time_mod.sleep(wait)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "shadow-fomc-collector/0.1"}),
                                    timeout=30) as resp:
            data = json.load(resp)
    except Exception as e:
        raise EconError(secrets_env.redact(f"FRED request failed for {keyless}: {e}", key))
    finally:
        _last[0] = time_mod.time()
    cache.write_text(json.dumps(data))
    return data


def as_of_date(cutoff: datetime) -> date:
    """The last calendar day (ET) strictly before the cutoff instant."""
    return (cutoff - timedelta(seconds=1)).astimezone(snap.ET).date()


def _shift(d: str, months: int) -> str:
    y, m = int(d[:4]), int(d[5:7])
    total = y * 12 + (m - 1) + months
    return f"{total // 12:04d}-{total % 12 + 1:02d}-{d[8:10]}"


def derive(kind: Optional[str], obs: List[dict]) -> List[dict]:
    """Derived figures matched by calendar date, never by position, so a missing month
    (e.g. a release skipped during a government shutdown) gives no value instead of a wrong one."""
    values = {o["date"]: float(o["value"]) for o in obs if o["value"] not in (".", "")}
    back = {"pct_change_12": -12, "monthly_change": -1, "annualized_qoq": -3}.get(kind)
    out = []
    if back is None:
        return out
    for d in sorted(values):
        prev = values.get(_shift(d, back))
        if prev is None:
            continue
        if kind == "pct_change_12":
            v = round(100 * (values[d] / prev - 1), 2)
        elif kind == "monthly_change":
            v = round(values[d] - prev, 1)
        else:
            v = round(100 * ((values[d] / prev) ** 4 - 1), 2)
        out.append({"date": d, "value": v})
    return out


DERIVE_TEXT = {
    "pct_change_12": "percent change from 12 months earlier",
    "monthly_change": "change from the previous month (thousands)",
    "annualized_qoq": "quarter-over-quarter growth at an annual rate (percent)",
}


def collect(name: str, refresh: bool = False, today: Optional[date] = None) -> dict:
    meetings = snap.load_meetings()
    if name not in meetings:
        raise EconError(f"unknown snapshot {name!r}")
    meeting = meetings[name]
    d = snap.SNAPSHOTS_DIR / name
    if not d.exists():
        snap.init_snapshot(d, name, meeting)
    if (d / snap.FROZEN).exists():
        raise EconError(f"{name} is frozen; collection would change it")
    cutoff = snap.compute_cutoffs(meeting).data
    target = as_of_date(cutoff)
    today = today or datetime.now(snap.ET).date()
    as_of = min(target, today)
    provisional = as_of < target
    start = date(as_of.year - HISTORY_YEARS, 1, 1).isoformat()

    manifest = snap.read_manifest(d)
    for i in manifest["items"]:
        if i["id"].startswith(PREFIX):
            (d / i["path"]).unlink(missing_ok=True)
    removed = sum(i["id"].startswith(PREFIX) for i in manifest["items"])
    manifest["items"] = [i for i in manifest["items"] if not i["id"].startswith(PREFIX)]
    snap.write_manifest(d, manifest)

    summary = {}
    retrieved = datetime.now(snap.ET).replace(microsecond=0).isoformat()
    for sid, meta in SERIES.items():
        obs = fred("series/observations", refresh, series_id=sid, realtime_start=as_of.isoformat(),
                   realtime_end=as_of.isoformat(), observation_start=start)["observations"]
        vintages = fred("series/vintagedates", refresh, series_id=sid, realtime_end=as_of.isoformat(),
                        limit=10000)["vintage_dates"]
        vintage = max(v for v in vintages if v <= as_of.isoformat())
        clean = [{"date": o["date"], "value": o["value"]} for o in obs if o["value"] not in (".", "")]
        if not clean:
            raise EconError(f"{sid}: no observations as of {as_of}")
        record = {
            "series_id": sid, "name": meta["name"], "as_of": as_of.isoformat(), "vintage_date": vintage,
            "provisional": provisional, "target_as_of": target.isoformat(),
            "latest": clean[-1], "observations": clean,
            "derived": {"method": DERIVE_TEXT.get(meta["derive"]), "values": derive(meta["derive"], clean)}
            if meta["derive"] else None,
            "source": "ALFRED (St. Louis Fed), realtime_start = realtime_end = as_of",
        }
        snap.add_item(d, meeting, {
            "id": f"{PREFIX}{sid}", "type": "economic_data", "title": f"{meta['name']} ({sid}) as of {as_of}",
            "source_url": f"https://alfred.stlouisfed.org/series?seid={sid}",
            "published_at": vintage,  # bare date: end of that day ET (D13), always before the cutoff
            "retrieved_at": retrieved, "path": f"items/econ_data/{sid}.json",
        }, (json.dumps(record, indent=1) + "\n").encode())
        summary[sid] = (clean[-1]["date"], clean[-1]["value"], vintage)
    errors = snap.validate(d, meeting)
    if errors:
        raise EconError("snapshot failed validation:\n  " + "\n  ".join(errors))
    return {"snapshot": name, "as_of": as_of.isoformat(), "target": target.isoformat(),
            "provisional": provisional, "removed": removed, "summary": summary}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Collect economic data as first known before a meeting (#4).")
    parser.add_argument("snapshot")
    parser.add_argument("--refresh", action="store_true", help="refetch instead of using the cache")
    args = parser.parse_args(argv)
    try:
        r = collect(args.snapshot, args.refresh)
    except (EconError, secrets_env.MissingKey, snap.SnapshotError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    note = f" — PROVISIONAL: target as-of {r['target']} is in the future; rerun then" if r["provisional"] else ""
    print(f"{r['snapshot']}: data as of {r['as_of']}{note}; replaced {r['removed']} items")
    for sid, (obs_date, value, vintage) in r["summary"].items():
        print(f"  {sid:14} latest {obs_date} = {value:>10}  (vintage {vintage})")
    import verify_snapshot
    return verify_snapshot.main([])


if __name__ == "__main__":
    sys.exit(main())
