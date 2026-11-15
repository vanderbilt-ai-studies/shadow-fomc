## Committee run score — 2026-09-16

Actual: **raise_25** to [3.75, 4.0], vote 12-0, dissenters: none.

| Item | Model | Baselines |
| --- | --- | --- |
| Decision (D33, official) | raise_25 ✓ | no change: hold ✗; market (D2): raise_25 ✓ (90.7% on actual) |
| Decision (D32, comparison) | raise_25 ✓ | |
| Vote count | 12-0 | |
| Dissenters | none | |
| Member votes on the actual proposal | 12 of 12 | majority: 12 of 12; repeat dissenters: 9 of 12 |
| Dissent Brier | 0.012 | majority: 0.028; repeat: 0.065 |
| Rate dissents, voter + lean (precision / recall) | — / — (predicted: none) | no dissents: — / —; last meeting's: 0.0 / — |
| Guidance dissents, voter + lean (precision / recall) | — / — (predicted: none) | no dissents: — / —; last meeting's: — / — |
| Statement word similarity | 0.768 | copy last: 0.644 |
| Statement changed sentences (precision / recall) | 1.0 / 0.5 | copy last: changes none |
| Dots median (12 voters of 18 participants who submitted projections) | {'2026': 3.875, '2027': 3.625, '2028': 3.375, 'Longer run': 3.0} | repeat last SEP: {'2026': 3.8, '2027': 3.6, '2028': 3.4, 'Longer run': 3.1} |
| Dots abs. error vs. actual {'2026': 4.1, '2027': 4.1, '2028': 3.9, '2029': 3.6, 'Longer run': 3.2} | {'2026': 0.225, '2027': 0.475, '2028': 0.525, 'Longer run': 0.2} | {'2026': 0.3, '2027': 0.5, '2028': 0.5, 'Longer run': 0.1} |

Dissent precision is — when none were predicted; recall is — when none occurred.

Market pricing (D2): {'raise_25': 90.7, 'hold': 9.3} as of 2026-09-14; source CME FedWatch as reported by 247 Wall St (2026-09-14).

### Run notes
- Fresh first round (12 member calls), Chair computed (D33 official: preferred policies **6 hold vs 6 +25**, a tie broken by the Chair's preference for +25; D32 comparison: +25), 0 second calls, 1 statement call. Snapshot not frozen (owner's decision); marked in run.json.
- **Tokens: 987,184** (members 919,737, about 76,644 each; statement 67,447; Chair 0; second calls 0).
- The Chair rule was a coin flip this time: the stored first round had 8 hike vs 4 hold; this fresh round has 6 vs 6, so +25 depended on Warsh's preference.

### Memorization probe (D5, #12)
Backtest, reported separately from December. Probe with no inputs (2026-11-15): **does not appear to know**. The model guessed a 25 bp cut to 3.25–3.50 as a self-reported guess (confidence 10); the January 2026 control was recalled exactly, so the probe can detect recall. Scores above are not adjusted. Details: [memorization probe](../../memorization-probe/README.md).
