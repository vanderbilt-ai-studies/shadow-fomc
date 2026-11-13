# Data sources and access

| Source | What | Access | Collector |
| --- | --- | --- | --- |
| federalreserve.gov | Statements, implementation notes, minutes, SEP, calendar, Board speeches and testimony, press-conference transcripts | Public pages and JSON feeds; no login | `collect_fed_records.py`, `collect_speeches.py` |
| Reserve Bank sites (NY, Cleveland, Minneapolis, Dallas, Philadelphia) | Presidents' speeches, essays, dissent statements | Public pages; Cleveland via its sitemap | `collect_speeches.py` (`member-sources.json`) |
| ALFRED (St. Louis Fed) | Economic data **as first known** on a past date (vintages) | FRED API; **needs a free API key** | `collect_econ_data.py` |

## Economic data (issue #4, SPEC D8)

- **Route:** FRED API `series/observations` with `realtime_start = realtime_end = as-of date`, which
  returns the values as they stood that day. `series/vintagedates` gives the release (vintage) date
  used as each item's `published_at`.
- **As-of date:** the last day before the snapshot's data cutoff (e.g. Dec 7 for the final
  December snapshot, Nov 27 for the early one, Sep 14 for September).
- **Series:** UNRATE, PAYEMS, CPIAUCSL, CPILFESL, PCEPI, PCEPILFE, GDPC1, CES0500000003, DGS10.
  Index series also store 12-month percent changes; payrolls store monthly changes; GDP stores
  annualized quarterly growth. Each derived figure says how it was computed.
- **Key:** read from the `FRED_API_KEY` environment variable, or from `.env` in the repo root
  (ignored by git). Never written to disk, logs, or output; the cache is keyed by the request
  without the key, and tests fail if the key appears in the cache or any tracked file.
- **Limits:** requests are spaced 0.6 s apart and cached in `data/.cache/fred/`. ALFRED refuses
  full revision-history queries for daily series, so the 10-year yield (not revised) is skipped
  by the vintage check. A snapshot whose as-of date is still in the future is collected with
  today's data and marked **provisional** until rerun on or after that date.
