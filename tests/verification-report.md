# Verification report

Generated 2026-11-12 19:15 EST by `scripts/verify_snapshot.py`, which runs after every collector. **Skim the first two sections**; the table below is the detail.

**4 snapshots · 57 passed · 0 failed · 9 need you · 32 notes**

## Failed

None.

## Needs you

- **2026-09-16** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Bowman 2026-03-31 "Supporting Small Businesses" (included); Cook 2026-06-24 "Welcome Remarks" (included); Cook 2026-05-27 "The Opportunities and Risks AI Presents for t" (included); Cook 2026-05-08 "Perspectives on Tokenization and Implications" (included); Cook 2026-03-26 "Reflections on Financial Stability" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included); Logan 2026-04-02 "The banking system and the demand for reserve" (included)
- **2026-10-28** — Speeches: every voter has evidence: no speeches in the window for: Neel Kashkari
- **2026-10-28** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Cook 2026-05-27 "The Opportunities and Risks AI Presents for t" (included); Cook 2026-05-08 "Perspectives on Tokenization and Implications" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (included)
- **2026-12-09-early** — Roster note: Minutes for 2026-10-28 are not released before the cutoff (or not yet). Roster taken from the 2026-09-16 minutes. Rerun after the 2026-10-28 minutes are released.
- **2026-12-09-early** — Speeches: every voter has evidence: no speeches in the window for: Neel Kashkari
- **2026-12-09-early** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included)
- **2026-12-09-final** — Roster note: Minutes for 2026-10-28 are not released before the cutoff (or not yet). Roster taken from the 2026-09-16 minutes. Rerun after the 2026-10-28 minutes are released.
- **2026-12-09-final** — Speeches: every voter has evidence: no speeches in the window for: Neel Kashkari
- **2026-12-09-final** — Speeches: topic unclear — your call (D20): set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included)

## All checks

### 2026-09-16

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 95 items |
| Manual spot-checks still open | INFO | 0 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Vote counts add up | PASS | 8 meetings, 16 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-07-29) are in the roster | PASS | Beth M. Hammack, Neel Kashkari, Lorie K. Logan |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-07-29 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-06-17 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the June 16–17, 2026, meeting; one of these 18" |
| SEP 2026-06-17 medians recomputed from dots match Table 1 | PASS | 4 horizons agree |
| Statement 2026-07-29 matches the Fed's page (independent extraction) | PASS | 5 paragraphs identical |
| Speeches: every voter has evidence | PASS | 12 voters, 76 items, 6 dissent statements |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 4, Williams 5, Barr 9, Cook 6, Jefferson 4, Paulson 9, Powell 9, Waller 8, Hammack 5, Kashkari 1, Logan 6 |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-03-05 to before 2026-09-05 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (3 in 6 months), Hammack (2 in 6 months), Powell (2 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 82 items have text |
| Speeches: listed date appears on the item's page | PASS | 82 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 155 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Paulson 2026-04-14, Paulson 2026-01-03, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Kashkari 2025-11-17 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy items ranked ahead of other topics (D20) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Bowman 2026-03-31 "Supporting Small Businesses" (included); Cook 2026-06-24 "Welcome Remarks" (included); Cook 2026-05-27 "The Opportunities and Risks AI Presents for t" (included); Cook 2026-05-08 "Perspectives on Tokenization and Implications" (included); Cook 2026-03-26 "Reflections on Financial Stability" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included); Logan 2026-04-02 "The banking system and the demand for reserve" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Paulson 8 economy/unclear + 1 other; Waller 7 economy/unclear + 1 other; Powell 5 economy/unclear + 2 other; Barr 5 economy/unclear + 4 other; Bowman 2 economy/unclear + 8 other |

### 2026-10-28

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 94 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
| Vote counts add up | PASS | 8 meetings, 15 dissents |
| Dissent type and lean labeled | PASS | every dissent has type (rate/guidance) and lean |
| Previous meeting's dissenters (2026-09-16) are in the roster | PASS | no dissents |
| Earlier dissenters who no longer vote | INFO | Austan D. Goolsbee, Jeffrey R. Schmid, Stephen I. Miran |
| Roster has 12 voters including the Chair | PASS | 12 voters; Chair: Kevin Warsh; from minutes of the 2026-09-16 meeting |
| Roster note | INFO | Roster is the previous meeting's voters; check for Board changes or alternates since then. |
| SEP 2026-09-16 dot counts match participant count | PASS | 2026: 18, 2027: 18, 2028: 17, 2029: 17, Longer run: 18 — "Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of the" |
| SEP 2026-09-16 medians recomputed from dots match Table 1 | PASS | 5 horizons agree |
| Statement 2026-09-16 matches the Fed's page (independent extraction) | PASS | 4 paragraphs identical |
| Speeches: every voter has evidence | NEEDS YOU | no speeches in the window for: Neel Kashkari |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 5, Williams 5, Barr 7, Cook 7, Hammack 6, Jefferson 4, Logan 7, Paulson 9, Powell 5 |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-04-17 to before 2026-10-17 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (2 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 81 items have text |
| Speeches: listed date appears on the item's page | PASS | 81 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 152 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 12: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Kashkari 2025-11-17, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy items ranked ahead of other topics (D20) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Cook 2026-05-27 "The Opportunities and Risks AI Presents for t" (included); Cook 2026-05-08 "Perspectives on Tokenization and Implications" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Logan 2026-05-10 "Look Up: Remarks at Duke University Economics" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included); Waller 2026-05-08 "Update On Federal Reserve Bank Operations" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Paulson 8 economy/unclear + 1 other; Waller 8 economy/unclear + 2 other; Powell 3 economy/unclear + 1 other; Barr 4 economy/unclear + 3 other; Bowman 1 economy/unclear + 9 other |

### 2026-12-09-early

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 90 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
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
| Speeches: every voter has evidence | NEEDS YOU | no speeches in the window for: Neel Kashkari |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 6, Williams 4, Barr 6, Cook 5, Hammack 5, Jefferson 8, Logan 7, Paulson 8, Powell 4, Waller 8 |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-05-28 to before 2026-11-28 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (3 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months), Jefferson (3 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 77 items have text |
| Speeches: listed date appears on the item's page | PASS | 77 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28), Cook (2026-10-28), Hammack (2026-10-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 134 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy items ranked ahead of other topics (D20) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Waller 5 economy/unclear + 3 other; Powell 3 economy/unclear + 1 other; Barr 4 economy/unclear + 2 other; Bowman 2 economy/unclear + 8 other |

### 2026-12-09-final

| Check | Result | Detail |
| --- | --- | --- |
| Nothing past its cutoff; manifest valid | PASS | 90 items |
| Manual spot-checks still open | INFO | 2 box(es) in tests/spot-checks.md not covered by automation or a cross-check |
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
| Speeches: every voter has evidence | NEEDS YOU | no speeches in the window for: Neel Kashkari |
| Speeches: members with fewer than 10 in the window (hard case) | INFO | Warsh 6, Williams 4, Barr 6, Cook 5, Hammack 5, Jefferson 8, Logan 7, Paulson 8, Powell 4, Waller 8 |
| Speeches: inside the window (6 months, or 12 if extended), at most 10 per member | PASS | 6-month window 2026-05-28 to before 2026-11-28 |
| Speeches: windows extended to 12 months (D19) | INFO | Paulson (2 in 6 months), Hammack (3 in 6 months), Powell (1 in 6 months), Warsh (2 in 6 months), Kashkari (0 in 6 months), Jefferson (3 in 6 months) |
| Speeches: no video-only items included (D18) | PASS | 77 items have text |
| Speeches: listed date appears on the item's page | PASS | 77 dates confirmed |
| Speeches: published dissent statements found for current voters' dissents | INFO | none published or found for: Waller (2026-01-28), Cook (2026-10-28), Hammack (2026-10-28) |
| Speeches: every inclusion and exclusion logged with a reason | PASS | 134 decisions logged |
| Speeches: video-only items excluded (D18) | INFO | 11: Kashkari 2026-09-30, Kashkari 2026-06-26, Kashkari 2026-06-02, Kashkari 2026-05-13, Kashkari 2026-05-07, Kashkari 2026-03-03, Kashkari 2026-02-19, Kashkari 2026-01-14, Kashkari 2026-01-04, Paulson 2026-04-14, Paulson 2026-01-03 |
| Speeches: Chair's press conferences in the window included (D19) | PASS | 4 of 4 on the calendar |
| Speeches: economy items ranked ahead of other topics (D20) | PASS | ranking consistent |
| Speeches: topic unclear — your call (D20) | NEEDS YOU | set "call" to economy or other in data/topic-calls.json, then rerun: Barr 2026-11-12 "American Inequality and the Future of AI" (included); Cook 2026-09-28 "An Update on AI and the Economy" (included); Cook 2026-06-24 "Welcome Remarks" (included); Hammack 2026-11-05 "Reserve Currencies and Stablecoins" (included); Jefferson 2026-09-22 "Discount Window Modernization and Treasury Ma" (included); Logan 2026-07-09 "Opening remarks for ‘Market Liquidity and Lev" (included); Powell 2026-05-31 "Acceptance Remarks" (included); Powell 2026-01-11 "Statement from Federal Reserve Chair Jerome H" (included) |
| Speeches: kept items that are off-topic (filling the cap) | INFO | Waller 5 economy/unclear + 3 other; Powell 3 economy/unclear + 1 other; Barr 4 economy/unclear + 2 other; Bowman 2 economy/unclear + 8 other |
