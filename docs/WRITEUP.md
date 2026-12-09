# Shadow FOMC: write-up

*Simulation — not statements by Federal Reserve officials.* Quotes and votes attributed to members in this project are agent output, not anything a real official said.

## What the project is

Shadow FOMC is a multi-agent simulation of the Federal Open Market Committee built as Claude skills. Twelve agents, one per 2026 voting member, read only what was public before a meeting's cutoff, then hold the meeting: each gives an economy view, a preferred policy and a voting rule; a Chair rule picks the proposal; members vote; a statement writer edits the previous statement. The prediction for December 9, 2026 is committed before the 2 p.m. ET announcement and scored afterwards. September and October 2026 are backtests that supported the build. [SPEC.md](../SPEC.md) is the source of truth; every decision I made is recorded in [SPEC §9](../SPEC.md#9-decisions) (D1–D49).

## How it works

1. **Frozen inputs with cutoffs.** Each meeting gets a snapshot: Fed records, voters' speeches and testimony, and economic data as first released. Members' own words stop at the blackout; records and data stop the night before ([D12](../SPEC.md#9-decisions), [D13](../SPEC.md#9-decisions)). Every item stores its source URL and publication time, and a validator rejects anything after the cutoff ([snapshot.py](../scripts/snapshot.py)). Each collector ends by re-deriving facts by an independent route and rewriting [the verification report](../tests/verification-report.md) ([D17](../SPEC.md#9-decisions)). Snapshots are frozen by hash before their runs, and each run records the hash it read; September, October and the early December snapshot are frozen, and the final December snapshot is frozen on Dec 7–8 before its runs.
2. **Member skills hold reasoning, not evidence** ([D1](../SPEC.md#9-decisions)). Profiles are versioned and may cite only evidence before the earliest backtest cutoff ([build_member_skills.py](../scripts/build_member_skills.py)). At run time each member reads one packet: its skill, a shared briefing, and a digest of verbatim quotes with item ids ([D25](../SPEC.md#9-decisions)).
3. **One call per member** returns a preferred policy, a voting rule for every option, and a dissent likelihood for each ([D29](../SPEC.md#9-decisions), [D30](../SPEC.md#9-decisions)). The Chair's proposal is computed, not generated: the majority of preferred policies, with ties to the Chair ([D33](../SPEC.md#9-decisions)). Members whose rule is unclear on the proposal get a second call. Repeated runs are pooled into one official prediction ([D35](../SPEC.md#9-decisions), [D36](../SPEC.md#9-decisions); [pool_runs.py](../scripts/pool_runs.py)).
4. **Scoring** compares rate, dissents (rate and guidance separately), statement and dots against the actual outcome and simple baselines: market pricing, no change, "everyone votes with the majority", "last meeting's dissenters dissent again", copy the last statement, repeat the last SEP ([score_committee.py](../scripts/score_committee.py), [D31](../SPEC.md#9-decisions)). Scoring was frozen before December ([#12](../../../issues/12)) and is now locked: the nine scoring files and their tests are fingerprinted at the commit where the evaluation standards were approved, and a test fails if any changes ([#18](../../../issues/18), [scorer_lock.py](../scripts/scorer_lock.py)).

## How it's evaluated

Before the final December runs I wrote down who the project is for, what a good result is, what "good enough" means and which results would look good without being good, and set nine criteria with a source, a grader, a baseline and a pass standard each ([SPEC §6a](../SPEC.md#6a-evaluation-d43-15), D43). Two are gates (no hindsight in the inputs; published before 2 p.m. ET on decision day). The rest cover the rate call, dissents and votes, statement edits, dots, cost, grounded reasoning and whether a reader understands the result. Because the market already prices the rate, the project counts as adding value only if the rate call is right **and** the dissents or the statement beat their baselines.

Three kinds of grader check the work. **Code** checks what is exact: every citation resolves, votes and dissents, the statement diff. **A model** checks judgment: does each member's stated view follow from the evidence it cites ([D44](../SPEC.md#9-decisions), [#17](../../../issues/17))? The grader is a different model from the members (Sonnet vs Opus), sees only the lines that member saw, and each batch hides planted mismatches it must catch or its grades aren't trusted. On the two early December runs it caught 8 of 8 planted mismatches and found all 24 members' views consistent with their sources, though half the preferred-policy reasons went partly beyond the cited lines (usually reasoning carried over from the member's profile). Its first attempt had a bug of mine: the packet builder dropped lines the members quoted, so I fixed it, re-graded, and kept both attempts ([grades](../results/2026-12-09-early/reasoning-grades/)). **A person** checks what only a person can: I read three members per final run ([calibration sheet](../tests/reasoning-grader-calibration.md), which also measures how often the model grader agrees with me), and one reader who doesn't follow the Fed tries the page ([peer trial](../tests/peer-trial.md)).

## How I directed the agents

I worked one issue at a time, each with acceptance criteria and explicit stop rules in [CLAUDE.md](../CLAUDE.md): stop when the checks pass, when a decision isn't in SPEC §9, or after two failed attempts at the same check; ask before any run that goes through the full committee more than once; never report a check as passing that wasn't run. I approved every issue closure, decision and freeze. Topic calls for borderline speeches were proposed by the agent with a reason and approved by me before use ([D23](../SPEC.md#9-decisions)). After each batch of member skills I wrote the review myself ([batch 1](../tests/batch1-results.md#owner-review-batch-1), [batch 2](../tests/batch2-results.md#owner-review-batch-2)). Decisions that could be tuned to the answer were pre-registered before any December data: the Chair rule (D33), pooling across runs (D35) and its tie-break (D36). To save tokens for December, I cut repeat runs ([D34](../SPEC.md#9-decisions)) and skipped the rehearsal committee run while keeping its dry run ([D37](../SPEC.md#9-decisions), [rehearsal log](../tests/rehearsal-20261115.md)). The evaluation standards were written and approved before the final runs and the decision (D43), and from then on any failure gets its own issue before the fix, with the result before and after ([SPEC §8](../SPEC.md#8-boundaries)). I also checked the agents' work by hand: I recomputed the copy-last statement score independently and found a display error in the worksheet, which is now guarded by a test ([hand check](../tests/copy-last-hand-check.md)).

## What testing changed

- **A shutdown gap inflated CPI.** October 2025 CPI was never published, and 12-month changes were computed by position, so August 2026 inflation showed 3.71% instead of 3.35%. A member run flagged it. Derived values now match by calendar date, the check was made independent so it fails on the old values, and the snapshots were recollected ([pilot results](../tests/member-pilot.md#what-happened-between-run-1-and-run-2)).
- **Cheap digests dropped the decisive evidence.** Cutting packets to about 12k tokens (D25) made both September runs expect a hold when the Chair proposed a hike. The mechanical selection favoured keyword-dense remarks over conclusions and cut conditionals in half. D27 ranked stance and conclusion sentences first and kept conditionals whole; one run still missed because the briefing lacked the minutes' report that markets fully priced a September hike. D28 added a market-expectations section and scored members on the actual proposal; the next digest run matched 4 of 4 ([pilot results](../tests/member-pilot.md#digest-version-d25-digest-run-1), [D27](../SPEC.md#9-decisions), [D28](../SPEC.md#9-decisions)).
- **The first Chair rule failed October.** D32 proposed the option with the broadest support. Voting rules state what members would accept, not what they prefer, and doves would accept a hike, so D32 picked +25 in October when the Committee held. D33 uses preferred policies instead. It was chosen after seeing October, so October is in-sample for the Chair rule and December is the clean test ([Chair results](../tests/chair-and-statement-results.md)). The first fresh September run then produced a 6–6 tie broken by the Chair, which led to pooling repeat runs (D35).
- **Memorization probe with a control.** A fresh model call given only a date recalled the January 2026 meeting exactly (hold, 10–2, Miran and Waller), so the probe can detect recall. For September and October it guessed a 25 bp cut and called it a guess. The backtests stay flagged as supporting evidence, but recall does not explain them ([probe](../results/memorization-probe/README.md)).
- **Speeches show preferences, not dissent thresholds.** Logan signaled more tightening and did not dissent in October; Cook signaled little and did. I chose not to revise either profile, because refitting after seeing October would void the test ([SPEC §10](../SPEC.md#10-known-limitations)).

## Backtest results

Each backtest has a stored first round (the batch outputs) and one fresh committee run ([September](../results/2026-09-16/run-1/score.md), [October](../results/2026-10-28/run-1/score.md)).

| | September (+25, 12–0) | October (hold, 10–2: Hammack, Cook) |
| --- | --- | --- |
| Official decision (D33, fresh run) | +25 ✓ | hold ✓ |
| Pooled across both rounds (D35) | +25 ✓ (14 vs 10) | hold ✓ (15 vs 9) |
| Market baseline (FedWatch via news) | +25 ✓ (90.7%) | hold ✓ (83%, six days stale) |
| No-change baseline | ✗ | ✓ |
| Member votes on the actual proposal (fresh) | 12/12; majority 12/12; repeat 9/12 | 10/12; majority 10/12; repeat 10/12 |
| Dissent Brier (fresh) | 0.012; baselines 0.028 / 0.065 | 0.134; baselines 0.139 / 0.141 |
| Rate dissents, voter + lean (fresh) | none predicted, none occurred | precision 0.5, recall 0.5 (Logan false, Cook missed) |
| Statement word similarity | 0.768; copy-last 0.644 | 0.883; copy-last 0.77 |
| Dots median (12 voters vs. 18 participants) | 3.875 vs actual 4.1 for 2026 | no SEP |

Stated plainly: the model's rate calls were right at both meetings, but so was market pricing, so the backtests do not show the model adding anything over the market on the rate decision. On member votes, the simplest baseline beats the model on the stored first round: everyone-with-the-majority scores **22 of 24** against the model's **21 of 24**, and its Brier score is better (0.095 vs 0.121 on batch 2) ([batch 2](../tests/batch2-results.md#baselines-d31)). In the fresh runs the model ties the majority baseline on votes and edges it on Brier. All misses are October dissent calls. The statement writer beats copy-last at both meetings, changing only sentences the Fed also changed. On dots the simulation beat repeat-last-SEP for 2026 and 2027 and lost for 2028 and the longer run, on a partial plot. A full committee run costs about 1–1.2M tokens.

## The interactive page

The results are presented as one linear walkthrough of a single meeting ([artifact/index.html](../artifact/index.html), private for now): the question and what markets expected, the inputs the simulation was allowed to see, the twelve simulated members and what each preferred, the Chair's proposal, the vote beside the real vote, the statement edits beside the Fed's, and how it scored against the baselines, ending in a one-screen overview with the details collapsed underneath. Every number comes from a data file generated from the run outputs, so the December results will drop in without editing the page, and every model output is labeled Simulated and every real outcome Actual ([D39–D41](../SPEC.md#9-decisions)). The opening screen carries a data and AI notice (D45), the overview shows the whole project, not just the walkthrough: the December live test with its timeline, the nine criteria with each one's current status computed from the repository, how the results are kept honest, the key decisions, and credits and AI use (D46). A second fresh-reader review then checked every screen as a newcomer and as a grader; the opening screen now gives the answer so far, past meetings are labeled as re-runs rather than predictions, and the December screen shows what will be compared with which baseline (D47, [review](../tests/readability-check-2.md)). Before finishing it I had a fresh agent with no project context read it as a student who knows nothing about the Fed; it reported 36 points of confusion, and the page was revised for each ([readability check](../tests/readability-check.md)).

## Limits

Two meetings with two actual dissents is a small sample. The profiles were written in November with knowledge of the fall, even though their cited evidence predates September. Non-dissenters' preferences can't be observed, so they are scored only against the decision. The simulated dot plot has 12 voters against about 18 participants. Agent isolation is by instruction. October's market number is stale. Full list: [SPEC §10](../SPEC.md#10-known-limitations).

## December 9, 2026 (pending)

Runs follow [#14](../../../issues/14). This section will be filled from `scripts/december_report.py 2026-12-09` after the decision. The market had 98.1% on a 1/4-point rise as of Nov 25, so a right rate call will show parity with the market, not an edge; the test is in the dissents, the statement and the dots. Each early run cost about 970k tokens (limit 1.3M).

| | Early (data through Nov 27) | Final (data through Dec 7) |
| --- | --- | --- |
| Official prediction (D35/D36) | a 1/4-point rise (reported beside the official one, not scored against the standards) | **a 1/4-point rise, to 4–4.25%** (official; [pooled-d35.md](../results/2026-12-09-final/pooled-d35.md)) |
| Pooled split | 22 of 24 preferences for +25; 2 for +50 (the simulated Waller, both runs) | 36 of 36 for +25 |
| Predicted dissenters | none (12–0 in both runs) | none (12–0 in all 3 runs) |
| Committed before 2 p.m. ET Dec 9 | yes, Nov 29 ([4581cbe](../../../commit/4581cbe), [6d79e26](../../../commit/6d79e26)) | yes, Dec 8 ([e9d32a9](../../../commit/e9d32a9)); market 94.9% on +25 as of Dec 8 |
| Actual decision | *pending* | *pending* |
| Decision vs. actual; vs. market | *pending* | *pending* |
| Dissents by type (P/R) vs. baselines | *pending* | *pending* |
| Statement vs. copy-last | *pending* | *pending* |
| Dots vs. repeat-last-SEP (partial) | *pending* | *pending* |

**What December tests:** D33 and D35 on data that didn't exist when they were chosen, and whether the unchanged Logan and Cook profiles miss again. *[Pending: one paragraph on what the result shows.]*

**Verdict against the standards** *(written by the agent at the owner's request, D48; from the December report and scores only, after Dec 9; [#21](../../../issues/21))*: *pending.*
