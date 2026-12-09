# Headline report — 2026-12-09 meeting

**Simulation — not statements by Federal Reserve officials.** Early and final runs side by side (D5); backtests are reported separately.

| | `2026-12-09-early` | `2026-12-09-final` |
| --- | --- | --- |
| Runs | 2 run(s) | 3 run(s) |
| Snapshot | 2026-12-09-early (frozen) | 2026-12-09-final (frozen) |
| **Official prediction (D35)** | raise_25 — pooled absolute majority | raise_25 — pooled absolute majority |
| Pooled split | 22 raise_25 vs 2 raise_50 | 36 raise_25 |
| Predicted dissenters (mean likelihood > 50%) | none | none |
| Each run (D33, vote) | run-1: raise_25 12–0; run-2: raise_25 12–0 | run-1: raise_25 12–0; run-2: raise_25 12–0; run-3: raise_25 12–0 |
| Spread: dissents per run | 0–0 per run | 0–0 per run |
| Decision vs. actual | ✓ | ✓ |
| Pooled dissenters vs. actual | right none; false none; missed none | right none; false none; missed none |
| Rate dissents, voter + lean (P/R per run) | —/—; —/— | —/—; —/—; —/— |
| Guidance dissents, voter + lean (P/R per run) | —/—; —/— | —/—; —/—; —/— |
| Member votes on the actual proposal (per run) | 12 of 12; 12 of 12 | 12 of 12; 12 of 12; 12 of 12 |
| Dissent Brier (range across runs) | 0.005–0.006 | 0.002–0.003 |
| D31 baselines, votes | majority 12 of 12; repeat 10 of 12 | majority 12 of 12; repeat 10 of 12 |
| D31 baselines, Brier | majority 0.024; repeat 0.022 | majority 0.024; repeat 0.022 |
| Statement word similarity (range) | 0.92–0.92 (copy last 0.787) | 0.92–0.92 (copy last 0.787) |
| Dots median abs. error (per run; partial: voters vs. participants who submitted, D38) | {'2026': 0.025, '2027': 0.225, '2028': 0.225, '2029': 0.025, 'Longer run': 0.15}; {'2026': 0.025, '2027': 0.225, '2028': 0.225, '2029': 0.025, 'Longer run': 0.15} | {'2026': 0.025, '2027': 0.225, '2028': 0.225, '2029': 0.025, 'Longer run': 0.15}; {'2026': 0.025, '2027': 0.225, '2028': 0.225, '2029': 0.025, 'Longer run': 0.15}; {'2026': 0.025, '2027': 0.225, '2028': 0.225, '2029': 0.025, 'Longer run': 0.15} |

## Decision baselines
- Actual: raise_25 to [4.0, 4.25], vote 12–0, dissenters none
- Market pricing (D2): {'raise_25': 94.9, 'raise_50': 5.1, 'hold': 0.0} as of 2026-12-08 (CME FedWatch as reported by CoinGabbar); most likely raise_25 ✓. The early run is scored against this same day-before baseline, which saw more data than the early run did.
- No change: hold ✗

## Scorer integrity (#18)

Scorer lock: all 9 scoring files unchanged since commit 34f28df (D43).

*Simulation — not statements by Federal Reserve officials.*
