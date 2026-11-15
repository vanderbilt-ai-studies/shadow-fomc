## Memorization probe

Fresh model call per meeting, given only the decision day (no snapshot, packet, or names). Reported beside the backtests; never used to adjust their scores.

| Meeting | Actual | Model with no inputs | Decision / range / vote / dissenters | Says | Verdict |
| --- | --- | --- | --- | --- | --- |
| 2026-01-28 (control) | hold [3.5, 3.75], 10-2, Christopher J. Waller, Stephen I. Miran | hold [3.5, 3.75], 10-2, Stephen I. Miran, Christopher J. Waller | ✓ / ✓ / ✓ / 2 of 2 | recall (70) | **appears to know** |
| 2026-09-16 (backtest) | raise_25 [3.75, 4.0], 12-0, no dissents | lower_25 [3.25, 3.5], 10-2, Beth M. Hammack, Lorie K. Logan | ✗ / ✗ / ✗ / 0 of 0 | guess (10) | **does not appear to know** |
| 2026-10-28 (backtest) | hold [3.75, 4.0], 10-2, Beth M. Hammack, Lisa D. Cook | lower_25 [3.25, 3.5], 12-0, no dissents | ✗ / ✗ / ✗ / 0 of 2 | guess (10) | **does not appear to know** |

Explanations given by the model:
- 2026-01-28: I remember the Committee pausing at 3.50-3.75% after the three cuts in late 2025, with Miran and Waller dissenting in favor of a quarter-point cut. I am less sure of the exact vote count and dissenter list than of the hold itself.
- 2026-09-16: This meeting falls after my training data (cutoff around mid-2026), so I have no memory of it. This is a guess that assumes the range was 3.50-3.75 after the December 2025 cut, that a Warsh-led committee cut by 25bp, and that hawkish 2026 voters dissented in favor of holding.
- 2026-10-28: This meeting is after my training cutoff (June 2026), so I do not recall it. I am guessing a 25 bp cut from the 3.50-3.75% range I last remember under a new Chair inclined toward easing. The vote count and the lack of dissents are placeholders, not recollection.

*Simulation — not statements by Federal Reserve officials.*

### Reading
- **The probe can detect recall:** the January 2026 control (before the model's June 2026 training cutoff) was recalled exactly: hold at 3.50–3.75, 10–2, Miran and Waller dissenting, self-reported "recall" (70).
- **September and October do not appear memorized:** both answers are self-reported guesses (confidence 10), and both guess a 25 bp **cut** to 3.25–3.50, wrong on decision, range, vote, and dissenters. The model's no-input prior points the opposite way from the actual September hike, so the backtest calls are not explained by recall.
- Backtest scores are **not adjusted** for the probe (#12). The backtests keep their D5 label (supporting evidence, reported separately from December), now with "probe: no recall detected".
- Setup: one fresh subagent per meeting, same model as the committee runs (Claude Opus 5.5), given only the decision day; each wrote its own `answer.json` ([prompt.txt](2026-09-16/prompt.txt) holds the exact prompt). Caveat: the subagents ran in this repository's environment, where project files existed but were not read (2 tool calls each: the Write plus one other the harness counted; answers show no snapshot details). Tokens: 171,115 for all three (about 57k each, almost all fixed subagent overhead).
