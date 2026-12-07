# December early vs final inputs (#4 last criterion), Dec 7, 2026

**Criterion (#4):** the two December snapshots differ only in data released between Nov 28 and Dec 7.
**Result: met.** Compared `data/snapshots/2026-12-09-early` (frozen Nov 29) with `2026-12-09-final`
(built Dec 7 with `collect_econ_data.py`, then `build_digests.py`; verification 21 passed, 0 failed).

## Snapshot files
- **Fed records and speeches:** all 109 files byte-for-byte identical. In the manifest the only change is `retrieved_at`;
  same 118 item ids in both.
- **Cutoffs:** Fed communication cutoff unchanged (Nov 28, 00:00 ET); data cutoff Nov 28 → Dec 8 (00:00 ET), as SPEC §4 sets.
- **Economic data:** all 9 series files differ, as below.

| Series | Vintage early → final | What changed | Why it's allowed |
| --- | --- | --- | --- |
| Unemployment rate (UNRATE) | Nov 6 → Dec 4 | November added (4.0); October 4.1 unchanged | Dec 4 jobs report |
| Nonfarm payrolls (PAYEMS) | Nov 6 → Dec 4 | November added (159,209); Sep 159,128 → 159,071 and Oct 159,293 → 159,215 revised | Dec 4 jobs report (revisions are part of it) |
| Average hourly earnings (CES0500000003) | Nov 6 → Dec 4 | November added (38.10); Sep 37.86 → 37.88 and Oct 38.00 → 38.02 revised | Dec 4 jobs report |
| 10-year Treasury yield (DGS10) | Nov 27 → Dec 4 | Nov 27 to Dec 3 added (4.94 … 5.08) | Daily values published Nov 30–Dec 4 |
| CPI, core CPI, PCE, core PCE, real GDP | unchanged | only the as-of date (Nov 27 → Dec 7) | no new release in the window |

## Digests
The 12 member digests are identical to the early ones (speeches didn't change). The economic briefing differs
only in its header (snapshot name, data cutoff) and in the economic-data lines for the series above.

**Known quirk, not changed:** in the briefing, daily 10-year yield values are labeled by month ("2026-12 5.06"),
the same as in the early briefing. Left as is, so the early and final runs read the same format.
