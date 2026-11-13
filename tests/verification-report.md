# Verification report

Generated 2026-11-12 19:35 EST by `scripts/verify_snapshot.py`, which runs after every collector. **Skim the first two sections**; the table below is the detail.

**4 snapshots · 76 passed · 0 failed · 8 need you · 39 notes**

## Failed

None.

## Needs you

- **2026-09-16** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Bowman 2026-03-31 "Supporting Small Businesses" (included); Cook 2026-06-24 "Welcome Remarks" (included); Cook 2026-05-27 "The Opportunities and Risks AI Presents for t" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (excluded); Logan 2026-04-02 "The banking system and the demand for reserve" (excluded); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included)
- **2026-10-28** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (excluded)
- **2026-12-09-early** — Economic data: provisional — as-of date still in the future: collected with today's data; rerun collect_econ_data.py on or after 2026-11-27
- **2026-12-09-early** — Roster note: Minutes for 2026-10-28 are not released before the cutoff (or not yet). Roster taken from the 2026-09-16 minutes. Rerun after the 2026-10-28 minutes are released.
- **2026-12-09-early** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included)
- **2026-12-09-final** — Economic data: provisional — as-of date still in the future: collected with today's data; rerun collect_econ_data.py on or after 2026-12-07
- **2026-12-09-final** — Roster note: Minutes for 2026-10-28 are not released before the cutoff (or not yet). Roster taken from the 2026-09-16 minutes. Rerun after the 2026-10-28 minutes are released.
- **2026-12-09-final** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included)

## All checks

### 2026-09-16

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 116 items |
| Manual spot-checks still open | INFO | 0 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-09-14 |
| Economic data: derived figures recompute from raw values | PASS | last 3 values of each derived series agree |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Economic data: latest values that are later estimates, not first releases | INFO | GDPC1 2026-04-01 (first release 24270.599, as-of value 24269.613) |
| Economic data: values revised since (shows the snapshot isn't today's data) | INFO | PAYEMS 2026-08-01: 159075 then, 159068 now; PCEPI 2026-07-01: 131.659 then, 131.187 now; PCEPILFE 2026-07-01: 130.658 then, 130.148 now; GDPC1 2026-04-01: 24269.613 then, 24408.011 now; CES0500000003 2026-08-01: 37.75 then, 37.76 now |
| Vote counts add up | PASS | 8 meetings, 16 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-07-29) are in the roster | PASS | Beth M. Hammack, Neel Kashkari, Lorie K. Logan |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-07-29 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-06-17 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the June 16–17, 2026, meeting; one of these 18" |
| SEP 2026-06-17 medians recomputed from dots match Table 1 | PASS | 4 horizons agree |
| Statement 2026-07-29 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 88 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 4, Bowman 7, Cook 6, Jefferson 9, Paulson 9, Powell 7, Hammack 5, Kashkari 1 |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-03-05 to before 2026-09-05 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (3 in 6 months), Hammack (2 in 6 months), Powell (2 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 94 items have text |
| Speeches: listed date appears on the item's page | PASS | 94 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 155 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Paulson 2026-04-14, Paulson 2026-01-03, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Kashkari 2025-11-17 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Bowman 2026-03-31 "Supporting Small Businesses" (included); Cook 2026-06-24 "Welcome Remarks" (included); Cook 2026-05-27 "The Opportunities and Risks AI Presents for t" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (excluded); Logan 2026-04-02 "The banking system and the demand for reserve" (excluded); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Paulson 8 economy/unclear + 1 other; Barr 8 economy/unclear + 2 other; Bowman 6 economy/unclear + 1 other |

### 2026-10-28

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 113 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-10-26 |
| Economic data: derived figures recompute from raw values | PASS | last 3 values of each derived series agree |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Economic data: latest values that are later estimates, not first releases | INFO | GDPC1 2026-04-01 (first release 24270.599, as-of value 24408.011) |
| Economic data: values revised since (shows the snapshot isn't today's data) | INFO | PAYEMS 2026-09-01: 159044 then, 159128 now; PCEPI 2026-08-01: 131.579 then, 131.611 now; PCEPILFE 2026-08-01: 130.455 then, 130.489 now; CES0500000003 2026-09-01: 37.81 then, 37.86 now |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-09-16) are in the roster | PASS | no dissents |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-09-16 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-09-16 matches the Fed's page (independent extraction) | PASS | 4 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 85 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 5, Bowman 5, Cook 7, Hammack 6, Jefferson 9, Paulson 9, Powell 4 |
| Speeches: thin evidence accepted by the owner (D22) | INFO | Neel Kashkari (2 dissent statements) |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-04-17 to before 2026-10-17 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (2 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 91 items have text |
| Speeches: listed date appears on the item's page | PASS | 91 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 152 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 12: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Kashkari 2025-11-17, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (excluded) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Paulson 8 economy/unclear + 1 other; Barr 8 economy/unclear + 2 other; Bowman 3 economy/unclear + 2 other |

### 2026-12-09-early

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 108 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-11-12 |
| Economic data: provisional — as-of date still in the future | NEEDS YOU | collected with today's data; rerun collect_econ_data.py on or after 2026-11-27 |
| Economic data: derived figures recompute from raw values | PASS | last 3 values of each derived series agree |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-10-28) are in the roster | PASS | Lisa D. Cook, Beth M. Hammack |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-09-16 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| Roster note | NEEDS YOU | Minutes for 2026-10-28 are not released before the cutoff (or not yet). Roster taken from the 2026-09-16 minutes. Rerun after the 2026-10-28 minutes are released. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-10-28 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 80 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 6, Barr 9, Bowman 6, Cook 6, Hammack 5, Jefferson 8, Logan 9, Paulson 8, Powell 3 |
| Speeches: thin evidence accepted by the owner (D22) | INFO | Neel Kashkari (2 dissent statements) |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-05-28 to before 2026-11-28 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (3 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months), Jefferson (3 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 86 items have text |
| Speeches: listed date appears on the item's page | PASS | 86 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28), Cook (2026-10-28), Hammack (2026-10-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 134 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Barr 8 economy/unclear + 1 other; Bowman 4 economy/unclear + 2 other |

### 2026-12-09-final

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 108 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Economic data: every agreed series present (D8) | PASS | 9 series |
| Economic data: as-of and vintage dates before the data cutoff | PASS | as of 2026-11-12 |
| Economic data: provisional — as-of date still in the future | NEEDS YOU | collected with today's data; rerun collect_econ_data.py on or after 2026-12-07 |
| Economic data: derived figures recompute from raw values | PASS | last 3 values of each derived series agree |
| Economic data: latest values are the vintage in effect on the as-of date | PASS | all match ALFRED's revision history (DGS10 skipped: not revised) |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-10-28) are in the roster | PASS | Lisa D. Cook, Beth M. Hammack |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-09-16 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| Roster note | NEEDS YOU | Minutes for 2026-10-28 are not released before the cutoff (or not yet). Roster taken from the 2026-09-16 minutes. Rerun after the 2026-10-28 minutes are released. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-10-28 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 80 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 6, Barr 9, Bowman 6, Cook 6, Hammack 5, Jefferson 8, Logan 9, Paulson 8, Powell 3 |
| Speeches: thin evidence accepted by the owner (D22) | INFO | Neel Kashkari (2 dissent statements) |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-05-28 to before 2026-11-28 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (3 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months), Jefferson (3 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 86 items have text |
| Speeches: listed date appears on the item's page | PASS | 86 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28), Cook (2026-10-28), Hammack (2026-10-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 134 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy first, reaching back 12 months; at most 2 non-economy (D20, D21) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Barr 8 economy/unclear + 1 other; Bowman 4 economy/unclear + 2 other |
