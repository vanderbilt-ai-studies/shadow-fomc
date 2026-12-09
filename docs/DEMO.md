# Shadow FOMC: recorded walkthrough

**Live page** (open to anyone signed in to the Vanderbilt Claude organization):
https://claude.ai/artifact/6pGgoyBAJPrrF8LEWszHPa?sk=TfpZo6mZU2HiwoUFan_WeA

If you can't open it, the screens below show every step in order, captured from the same page on
Nov 30, 2026 (commit 358a85a). To run it yourself: `python3 scripts/build_artifact_data.py`, then
`python3 -m http.server 8765 --directory artifact` and open http://127.0.0.1:8765/.

*Everything marked Simulated was written by AI and was never said by any Federal Reserve official.*

## December, scored (captured Dec 9, 2026, after the Fed's decision; commit 2e328a2)

The opening screen now answers all three questions: what it predicted, what the Fed decided (the same: a 1/4-point
rise, 12–0), and how it compared with the simple guesses.

![December scored: opening answers](demo/12-december-scored-opening.jpg)

"How it scored" for the official prediction: right on the decision, but the market had 94.9% on it.

![December scored: decision](demo/13-december-scored-decision.jpg)

Votes tie "everyone votes with the majority"; the statement is closer than copying the last one.

![December scored: votes and statement](demo/14-december-scored-votes-statement.jpg)

The overview ends with the plain-AI comparison and the verdict, written by the AI agent at the owner's request.

![December verdict](demo/15-december-verdict.jpg)

The rest of this page was captured before the decision.

## The opening screen
The question, then three labeled answers generated from the results: what it predicts for December,
what the Fed decided ("not announced yet" until Dec 9), and whether it beat the simple guesses. Below
them, a meeting picker: two past meetings re-run as practice, and December predicted before it happens.
(Opening screen recaptured Dec 5, after the practice peer trial.)

![Opening screen](demo/00-opening.jpg)

## Walking through one meeting (October 28, 2026: the one with real dissents)

**1. The question.** What the committee was deciding and what the market expected (83% on a hold).
Every screen says what kind of meeting this is: a past meeting, re-run, so not a clean test.

![The question](demo/01-question.jpg)

**2. The inputs.** The simulation could read only 117 public items, all dated before the cutoffs; the
bundle is frozen.

![The inputs](demo/02-inputs.jpg)

**3. The committee.** One seat per voting member, colored by the move that simulated member preferred.
Tap a seat to read its reasoning and sources.

![The committee](demo/03-committee.jpg)

**4. The Chair's proposal.** More than half preferred a hold, so the Chair proposed it. The rule we
dropped is shown faded. The summary below the chart notes that this rule was adopted after the backtests.

![The proposal](demo/04-proposal.jpg)

**5. The vote.** Simulated 10–2 beside the real 10–2: one real dissenter named (Hammack), one named
wrongly (Logan instead of Cook).

![The vote](demo/05-vote.jpg)

**6. The statement.** The AI's edits to the previous statement as a redline, one click from the
Fed's real edits.

![The statement](demo/06-statement.jpg)

**7. How it scored.** Against reality and simple baselines: right on the decision, but so was the
market; member votes tied the simplest baseline.

![How it scored](demo/07-scored.jpg)

## The overview

**December: the live test.** The early prediction, the market odds beside it (and why a right rate
call would only match the market), and the timeline.

![December](demo/08-overview-december.jpg)

**Results at a glance.** Each result next to its best simple baseline, including where it doesn't beat it.

![Results](demo/09-overview-results.jpg)

**How it's judged.** The nine tests set before the final runs, each with its status, computed from
the repository.

![How it's judged](demo/10-overview-judged.jpg)

Further down the overview: what testing caught, the limits, how the results are kept honest, the key
decisions, credits and AI use, the glossary, every member's full reasoning with sources, and the
backtest scoreboard.

## December before the decision

Nothing is scored yet. The scoring screen shows each simulated answer next to the baselines it has to
beat; the actual column fills in after the Fed announces on Dec 9.

![December, what will be compared](demo/11-december-what-will-be-compared.jpg)
