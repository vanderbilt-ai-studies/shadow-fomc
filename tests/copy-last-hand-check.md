# Copy-last baseline: September 2026 hand check (#12)

The copy-last baseline predicts that the September 16, 2026 statement is the July 29, 2026 statement unchanged. The scorer reports **changed sentences: none** (precision undefined, recall 0 of 6) and **word similarity 0.644**. This worksheet lays out every number so it can be checked by hand against the two statements: [July](https://www.federalreserve.gov/newsevents/pressreleases/monetary20260729a.htm), [September](https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm).

**Owner check:** - [x] My hand calculation matches the numbers below. *Owner note: "Recomputed independently on 2026-11-15; numbers match; one display typo fixed."* (The typo: the 30-word run below was shown ending "…at a solid pace", 31 words; the match ends at "solid", because July has "pace" and September "pace.".)

## 1. Which July sentences did the Fed change? (D3, primary metric)

A sentence counts as changed if it does not appear word for word in the September statement.

| # | July sentence (start) | In September word for word? |
| --- | --- | --- |
| 1 | The Federal Open Market Committee approved the following statement for release by a 9 – 3 vote: | No, changed (12 – 0) |
| 2 | The Committee decided to maintain the target range … at 3-1/2 to 3-3/4 percent, … | No, changed (raise to 3-3/4 to 4) |
| 3 | The Committee is continuing its policy of maintaining ample reserves in the banking system. | Yes |
| 4 | Economic activity is expanding at a solid pace despite elevated uncertainty that owes, in part, to the conflict … | No, changed |
| 5 | Productivity growth and capital investment are strong. | No, changed |
| 6 | Job gains have kept pace with the workforce, and the unemployment rate has changed little. | Yes |
| 7 | Inflation remains elevated relative to the Committee's 2 percent goal, in part reflecting supply shocks … | No, changed |
| 8 | The Committee will deliver price stability. | Yes |
| 9 | Voting against the monetary policy action were Beth M. Hammack, Neel Kashkari, and Lorie K. Logan, … | No, removed |

The Fed changed **6 of 9** sentences (1, 2, 4, 5, 7, 9). Copy-last changes none, so:
- **Precision** = right changes ÷ changes made = 0 ÷ 0: **undefined** (shown as "changes none").
- **Recall** = right changes ÷ the Fed's changes = 0 ÷ 6 = **0**.

## 2. Word similarity (D3, secondary metric)

Similarity = 2 × matched words ÷ (words in July + words in September), with words split on spaces and matched in order (Python `difflib.SequenceMatcher`, the same method the scorer uses for every statement).

- Words in July: **167**. Words in September: **131**. Total: 298.
- Matched words, in order: 13 + 1 + 5 + 8 + 2 + 30 + 1 + 3 + 2 + 3 + 17 + 5 + 6 = **96**.
- Similarity = 2 × 96 ÷ 298 = 192 ÷ 298 = **0.644**.

The 13 matched runs (length | text):

| Words | Run |
| --- | --- |
| 13 | The Federal Open Market Committee approved the following statement for release by a |
| 1 | – |
| 5 | vote: The Committee decided to |
| 8 | the target range for the federal funds rate |
| 2 | to 3-3/4 |
| 30 | percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system. Economic activity is expanding at a solid |
| 1 | elevated |
| 3 | in part, to |
| 2 | Productivity growth |
| 3 | and capital investment |
| 17 | Job gains have kept pace with the workforce, and the unemployment rate has changed little. Inflation remains |
| 5 | to the Committee's 2 percent |
| 6 | The Committee will deliver price stability. |

For comparison, the simulated September statement scored precision 1.0, recall 0.5, similarity 0.768 ([score](../results/2026-09-16/run-1/score.md)).

`tests/test_score_committee.py` recomputes these numbers from the snapshot files and fails if the scorer's copy-last figures drift from them.
