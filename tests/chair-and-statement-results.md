# Chair step (D32), statement writer (#8), and runner assembly (#9)

## Chair (D32): tested on stored first-round outputs (no new member runs)

First round: the stored outputs from the pilot (digest-run-3: Hammack, Williams), batch 1, and batch 2, so all 12 voters. One Chair run per meeting: `results/chair/<snapshot>/run-1/` (packet, inputs, outputs). Check: `python3 scripts/chair.py check`; score: `python3 scripts/chair.py score`.

| Meeting | Chair proposed | Actual | Expected vote | Actual vote | Expected dissenters | Actual dissenters | Tokens |
| --- | --- | --- | --- | --- | --- | --- | --- |
| September | +25 ✓ | +25 | 12–0 ✓ | 12–0 | none ✓ | none | 77,513 |
| October | **+25 ✗** | **hold** | 12–0 ✗ | 10–2 | none ✗ | Hammack, Cook | 76,607 |

**1 of 2 proposals right.** Both outputs pass the check: the vote adds up, and every member whose rule implies a dissent is listed.

**Why October fails: a flaw in D32 itself, which I flagged before running.** Members' rules state what they would *accept*, not what they *prefer*. In October all 12 rules say yes to +25, because doves would go along with a hike. A hold draws 2–3 expected dissents (hawks Hammack and Logan; Kashkari unclear). So "broadest support, fewest expected dissents" picks +25. By members' **preferred** policy, October was 7 hold vs. 5 hike and September 8 hike vs. 4 hold; a preference-based rule would have matched both actual decisions. The Chair followed D32 correctly (`close_call: false`, `chair_view_used: false`); the rule is what favours the side whose members dissent.

**Caution about fixing it:** switching to a preference-based rule after seeing October risks fitting the rule to the answer. The flaw was predictable from how the rules are defined (and was flagged before the runs), but December is the clean test of any change.

## Statement writer (#8)

`results/statement/2026-09-16/<test>/`; check `python3 scripts/statement.py check`, score `… score`.

| Test | Result |
| --- | --- |
| Actual September decision (+25, 12–0) on the July statement | Passes checks. It changed the vote line, the decision sentence, and dropped the dissent paragraph, **all changes the Fed also made (precision 1.0)**. It kept the economy and inflation sentences the Fed rewrote (recall 0.5) and omitted "by 1/4 percentage point". Word similarity to the real statement **0.768 vs. 0.644 for copy-last**, so it **beats the copy-last baseline**. 67,924 tokens. |
| July outcome repeated (no news) | Statement returned word for word (9 of 9 sentences); changes nothing. 68,338 tokens. |

Two scorer bugs found and fixed while scoring: sentences were split at initials ("Beth M."), and a bolded simulation label wasn't stripped.

## Runner (#9): assembly test from stored outputs

`results/2026-09-16/assembly-test/`: `prepare → chair → second → decision → assemble` on the stored September first round, Chair, and statement. It produced raise_25, 12–0, 0 second calls, statement check pass, with `prediction.json`, `transcript.md`, `statement.md`, `statement.diff`, `run.json`. No new model calls; the snapshot is unfrozen, so this is marked as a backtest assembly test.

Finding for #12: the 12 voters' 2026 dots have a **median of 3.875 (no further hike after September)**; the actual September SEP median was 4.1 (one more hike), a 25 bp miss. This is 12 of 19 participants (partial, D6 caveat).

## Cost of a full committee run (estimate from these runs)

12 members × ~76k + Chair ~77k + statement ~68k + second calls (0–2 × ~76k) ≈ **1.06–1.2M tokens per committee run**.
