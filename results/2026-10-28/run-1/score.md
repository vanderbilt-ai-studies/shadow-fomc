## Committee run score — 2026-10-28

Actual: **hold** to [3.75, 4.0], vote 10-2, dissenters: Beth M. Hammack, Lisa D. Cook.

| Item | Model | Baselines |
| --- | --- | --- |
| Decision (D33, official) | hold ✓ | no change: hold ✓; market (D2): hold ✓ (83.0% on actual) |
| Decision (D32, comparison) | raise_25 ✗ | |
| Vote count | 10-2 | |
| Dissenters | Beth M. Hammack, Lorie K. Logan | |
| Member votes on the actual proposal | 10 of 12 | majority: 10 of 12; repeat dissenters: 10 of 12 |
| Dissent Brier | 0.134 | majority: 0.139; repeat: 0.141 |
| Rate dissents, voter + lean (precision / recall) | 0.5 / 0.5 (predicted: Beth M. Hammack (hawkish), Lorie K. Logan (hawkish)) | no dissents: — / 0.0; last meeting's: — / 0.0 |
| Guidance dissents, voter + lean (precision / recall) | — / — (predicted: none) | no dissents: — / —; last meeting's: — / — |
| Statement word similarity | 0.883 | copy last: 0.77 |
| Statement changed sentences (precision / recall) | 1.0 / 0.75 | copy last: changes none |

Member vote misses: Lisa D. Cook, Lorie K. Logan.

Dissent precision is — when none were predicted; recall is — when none occurred.

Market pricing (D2): {'hold': 83.0, 'raise_25': 17.0} as of 2026-10-20; source CME FedWatch as reported by Norada Real Estate (2026-10-20). Note: STALE: as of 2026-10-20, 6 days before the data cutoff (last data day 2026-10-26). Kalshi 2026-10-26 close about 91.5% hold / 7.5% hike is a non-FedWatch cross-check only, not used for scoring

### Run notes
- Fresh first round (12 member calls), Chair computed (D33 official: preferred policies **8 hold vs 4 +25**, absolute majority; D32 comparison: +25 ✗), **2 second calls** (Hammack → no on hold, likelihood 60; Kashkari → yes, likelihood 42), 1 statement call. Snapshot not frozen (owner: wait for the October minutes on Nov 18); marked in run.json. Code version 1ff6b9b.
- **Tokens: 1,206,311** (members 971,075, about 80,923 each; second calls 162,865; statement 72,371; Chair 0).
- Same two misses as the stored batch round: **Logan** false dissent (prefers +25, rule "no" on hold at 60%) and **Cook** missed dissent (prefers hold, 10% on hold; she actually dissented for +25, rate/hawkish). Both are the known SPEC §10 limitation; profiles unchanged.
- The model ties the D31 baselines on member votes (10 of 12 each) and edges them on Brier (0.134 vs 0.139 / 0.141).
- **D35 pooled** (stored + fresh first rounds): 15 hold vs 9 +25 → hold ✓; dissenters by mean likelihood: Logan 75.0, Hammack 72.5 → Hammack ✓, Logan ✗, Cook missed. See [pooled-d35.md](../pooled-d35.md).

*Simulation — not statements by Federal Reserve officials.*

### Memorization probe (D5, #12)
Backtest, reported separately from December. Probe with no inputs (2026-11-15): **does not appear to know**. The model guessed a 25 bp cut to 3.25–3.50 as a self-reported guess (confidence 10); the January 2026 control was recalled exactly, so the probe can detect recall. Scores above are not adjusted. Details: [memorization probe](../../memorization-probe/README.md).
