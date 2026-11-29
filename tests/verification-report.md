# Verification report

Generated 2026-11-29 12:15 EST by `scripts/verify_snapshot.py`, which runs after every collector. **Skim the first two sections**; the table below is the detail.

**4 snapshots · 85 passed · 2 failed · 1 need you · 49 notes**

## Failed

- **2026-12-09-final** — Digests: every quote appears word for word in its cited item (D25): barr.md: cites speech:barr:2026-02-17:barr20260217a-htm, not in the snapshot; bowman.md: cites speech:bowman:2026-10-06:bowman20261006a-htm, not in the snapshot; bowman.md: cites speech:bowman:2026-10-06:bowman20261006a-htm, not in the snapshot; bowman.md: cites speech:bowman:2026-10-06:bowman20261006a-htm, not in the snapshot; briefing.md: cites fed:minutes-2026-09-16, not in the snapshot
- **2026-12-09-final** — Digests: strongest stance sentences, Chair conclusions, minutes policy discussion, market expectations included (D27, D28): Williams: 1 of top 5 missing, e.g. "But the current stance of monetary policy is well positioned to balanc"; Barr: 1 of top 5 missing, e.g. "If the economy evolves as I currently forecast, I expect it will be ap"; Jefferson: 1 of top 5 missing, e.g. "Conversely, if the neutral rate declines, then policy effectively beco"; Cook: 1 of top 5 missing, e.g. "I preferred to raise the target range another 1/4 percentage point."; briefing: 16 minutes policy-discussion sentences missing

## Needs you

- **2026-12-09-final** — Economic data: provisional — as-of date still in the future: collected with today's data; rerun collect_econ_data.py on or after 2026-12-07

## All checks

### 2026-09-16

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 120 items |
| Frozen snapshot unchanged | PASS |  |
| Manual spot-checks still open | INFO | 0 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Digests: every quote appears word for word in its cited item (D25) | PASS | 604 quotes in 13 files |
| Digests: members whose newest item is more than a month before the cutoff | INFO | bowman (2026-07-14, 53 days), hammack (2026-07-31, 36 days), jefferson (2026-07-16, 51 days), kashkari (2026-07-31, 36 days), logan (2026-07-31, 36 days), paulson (2026-05-19, 109 days), powell (2026-05-31, 97 days), williams (2026-07-15, 52 days) |
| Digests: strongest stance sentences, Chair conclusions, minutes policy discussion, market expectations included (D27, D28) | PASS | 12 members covered |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-09-14 |
| Economic data: derived figures recompute from raw values (matched by calendar date) | PASS | every derived value agrees |
| Economic data: missing observations in a series | INFO | UNRATE: no observation before 2025-11-01; CPIAUCSL: no observation before 2025-11-01; CPILFESL: no observation before 2025-11-01 |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Economic data: latest values that are later estimates, not first releases | INFO | GDPC1 2026-04-01 (first release 24270.599, as-of value 24269.613) |
| Economic data: values revised since (shows the snapshot isn't today's data) | INFO | PAYEMS 2026-08-01: 159075 then, 159068 now; PCEPI 2026-07-01: 131.659 then, 131.185 now; PCEPILFE 2026-07-01: 130.658 then, 130.148 now; GDPC1 2026-04-01: 24269.613 then, 24408.011 now; CES0500000003 2026-08-01: 37.75 then, 37.76 now |
| Vote counts add up | PASS | 8 meetings, 16 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-07-29) are in the roster | PASS | Beth M. Hammack, Neel Kashkari, Lorie K. Logan |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-07-29 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-06-17 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the June 16–17, 2026, meeting; one of these 18" |
| SEP 2026-06-17 medians recomputed from dots match Table 1 | PASS | 4 horizons agree |
| Statement 2026-07-29 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 92 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 4, Bowman 7, Cook 9, Paulson 9, Powell 7, Hammack 5, Kashkari 1 |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-03-05 to before 2026-09-05 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (3 in 6 months), Hammack (2 in 6 months), Powell (2 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 98 items have text |
| Speeches: listed date appears on the item's page | PASS | 98 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 155 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Paulson 2026-04-14, Paulson 2026-01-03, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Kashkari 2025-11-17 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Paulson 8 economy/unclear + 1 other; Powell 3 economy/unclear + 2 other; Cook 7 economy/unclear + 2 other; Logan 9 economy/unclear + 1 other; Bowman 5 economy/unclear + 2 other |

### 2026-10-28

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 117 items |
| Frozen snapshot unchanged | PASS |  |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Digests: every quote appears word for word in its cited item (D25) | PASS | 561 quotes in 13 files |
| Digests: members whose newest item is more than a month before the cutoff | INFO | kashkari (2026-07-31, 78 days), powell (2026-05-31, 139 days), warsh (2026-08-28, 50 days) |
| Digests: strongest stance sentences, Chair conclusions, minutes policy discussion, market expectations included (D27, D28) | PASS | 12 members covered |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-10-26 |
| Economic data: derived figures recompute from raw values (matched by calendar date) | PASS | every derived value agrees |
| Economic data: missing observations in a series | INFO | UNRATE: no observation before 2025-11-01; CPIAUCSL: no observation before 2025-11-01; CPILFESL: no observation before 2025-11-01 |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Economic data: latest values that are later estimates, not first releases | INFO | GDPC1 2026-04-01 (first release 24270.599, as-of value 24408.011) |
| Economic data: values revised since (shows the snapshot isn't today's data) | INFO | PAYEMS 2026-09-01: 159044 then, 159128 now; PCEPI 2026-08-01: 131.579 then, 131.625 now; PCEPILFE 2026-08-01: 130.455 then, 130.505 now; CES0500000003 2026-09-01: 37.81 then, 37.86 now |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-09-16) are in the roster | PASS | no dissents |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-09-16 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-09-16 matches the Fed's page (independent extraction) | PASS | 4 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 89 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 5, Bowman 5, Hammack 6, Paulson 9, Powell 4 |
| Speeches: thin evidence accepted by the owner (D22) | INFO | Neel Kashkari (2 dissent statements) |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-04-17 to before 2026-10-17 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (2 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 95 items have text |
| Speeches: listed date appears on the item's page | PASS | 95 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 152 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 12: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Kashkari 2025-11-17, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Paulson 8 economy/unclear + 1 other; Powell 1 economy/unclear + 2 other; Cook 9 economy/unclear + 1 other; Logan 9 economy/unclear + 1 other; Bowman 3 economy/unclear + 2 other |

### 2026-12-09-early

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 118 items |
| Frozen snapshot unchanged | PASS |  |
| Manual spot-checks still open | INFO | 0 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Digests: every quote appears word for word in its cited item (D25) | PASS | 534 quotes in 13 files |
| Digests: members whose newest item is more than a month before the cutoff | INFO | kashkari (2026-07-31, 120 days), powell (2026-05-31, 181 days) |
| Digests: strongest stance sentences, Chair conclusions, minutes policy discussion, market expectations included (D27, D28) | PASS | 12 members covered |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-11-27 |
| Economic data: derived figures recompute from raw values (matched by calendar date) | PASS | every derived value agrees |
| Economic data: missing observations in a series | INFO | UNRATE: no observation before 2025-11-01; CPIAUCSL: no observation before 2025-11-01; CPILFESL: no observation before 2025-11-01 |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Economic data: latest values that are later estimates, not first releases | INFO | GDPC1 2026-07-01 (first release 24611.077, as-of value 24665.201) |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-10-28) are in the roster | PASS | Lisa D. Cook, Beth M. Hammack |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-10-28 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-10-28 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 90 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 7, Bowman 6, Paulson 9, Powell 3, Cook 9, Hammack 6 |
| Speeches: thin evidence accepted by the owner (D22) | INFO | Neel Kashkari (2 dissent statements) |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-05-28 to before 2026-11-28 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (3 in 6 months), Powell (1 in 6 months), Warsh (3 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 96 items have text |
| Speeches: listed date appears on the item's page | PASS | 96 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28), Cook (2026-10-28), Hammack (2026-10-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 148 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 12: Kashkari 2026-11-18, Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Hammack 5 economy/unclear + 1 other; Powell 1 economy/unclear + 2 other; Cook 8 economy/unclear + 1 other; Bowman 4 economy/unclear + 2 other; Jefferson 9 economy/unclear + 1 other |

### 2026-12-09-final

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 118 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Digests: every quote appears word for word in its cited item (D25) | FAIL | barr.md: cites speech:barr:2026-02-17:barr20260217a-htm, not in the snapshot; bowman.md: cites speech:bowman:2026-10-06:bowman20261006a-htm, not in the snapshot; bowman.md: cites speech:bowman:2026-10-06:bowman20261006a-htm, not in the snapshot; bowman.md: cites speech:bowman:2026-10-06:bowman20261006a-htm, not in the snapshot; briefing.md: cites fed:minutes-2026-09-16, not in the snapshot |
| Digests: members whose newest item is more than a month before the cutoff | INFO | cook (2026-09-30, 59 days), jefferson (2026-10-01, 58 days), kashkari (2026-07-31, 120 days), powell (2026-05-31, 181 days), warsh (2026-08-28, 92 days), williams (2026-09-29, 60 days) |
| Digests: strongest stance sentences, Chair conclusions, minutes policy discussion, market expectations included (D27, D28) | FAIL | Williams: 1 of top 5 missing, e.g. "But the current stance of monetary policy is well positioned to balanc"; Barr: 1 of top 5 missing, e.g. "If the economy evolves as I currently forecast, I expect it will be ap"; Jefferson: 1 of top 5 missing, e.g. "Conversely, if the neutral rate declines, then policy effectively beco"; Cook: 1 of top 5 missing, e.g. "I preferred to raise the target range another 1/4 percentage point."; briefing: 16 minutes policy-discussion sentences missing |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-11-12 |
| Economic data: provisional — as-of date still in the future | NEEDS YOU | collected with today's data; rerun collect_econ_data.py on or after 2026-12-07 |
| Economic data: derived figures recompute from raw values (matched by calendar date) | PASS | every derived value agrees |
| Economic data: missing observations in a series | INFO | UNRATE: no observation before 2025-11-01; CPIAUCSL: no observation before 2025-11-01; CPILFESL: no observation before 2025-11-01 |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Economic data: values revised since (shows the snapshot isn't today's data) | INFO | PCEPI 2026-09-01: 132.257 then, 132.283 now; PCEPILFE 2026-09-01: 130.902 then, 130.929 now; GDPC1 2026-07-01: 24611.077 then, 24665.201 now |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-10-28) are in the roster | PASS | Lisa D. Cook, Beth M. Hammack |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-10-28 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-10-28 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 90 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 7, Bowman 6, Paulson 9, Powell 3, Cook 9, Hammack 6 |
| Speeches: thin evidence accepted by the owner (D22) | INFO | Neel Kashkari (2 dissent statements) |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-05-28 to before 2026-11-28 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (3 in 6 months), Powell (1 in 6 months), Warsh (3 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 96 items have text |
| Speeches: listed date appears on the item's page | PASS | 96 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28), Cook (2026-10-28), Hammack (2026-10-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 148 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 12: Kashkari 2026-11-18, Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Hammack 5 economy/unclear + 1 other; Powell 1 economy/unclear + 2 other; Cook 8 economy/unclear + 1 other; Bowman 4 economy/unclear + 2 other; Jefferson 9 economy/unclear + 1 other |
