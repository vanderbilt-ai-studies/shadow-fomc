# Handoff — Shadow FOMC (as of 2026-11-15, commit after eb74d26)

Read first: [CLAUDE.md](../CLAUDE.md) (agent rules, commands), [SPEC.md](../SPEC.md) (§9 decisions, §10 limitations), [README](../README.md) "Run the next meeting". The owner approves issues, decisions, freezes, and writes judgments (record them word for word).

## Issues
| # | State | Where it stands |
| --- | --- | --- |
| 1, 2, 3, 5 | closed | Snapshots, Fed records, speeches, pilot |
| 4 | open | Econ data built; **December snapshots provisional** until Nov 27 / Dec 7 reruns; last criterion (early vs final diff) pending |
| 6, 7 | open | Batch 1 and 2 **approved by owner**, not yet closed |
| 8 | open | Statement writer built and tested ([results](../tests/chair-and-statement-results.md)) |
| 9 | open | Runner built; fresh September committee run done; October run not started |
| 10 | open | Final artifact: not started |
| 11 | open | Market pricing: not started (`data/market-pricing.csv` doesn't exist; owner enters WIRP numbers) |
| 12 | open | Committee scorer + D31 baselines built ([score_committee.py](../scripts/score_committee.py)); **memorization probe not done**; criteria must be committed before Dec 9 |
| 13 | open | Rehearsal not started; holds all December rerun steps (see its comments) |

## Decisions (full text in SPEC §9)
D1 skills hold reasoning, snapshot holds dated evidence · D2 market pricing by hand (WIRP, FedWatch fallback) · D3 statement score: same sentences changed, then word similarity · D4 repeat runs (superseded by D26, D34) · D5 December is the headline; backtests flagged for memorization · D6 two December data freezes (Nov 28, Dec 7) · D7 speeches: 6 months, 10 per member, plus dissent statements · D8 nine FRED series · D9 skills in batches of 5 · D10 pilot = most divergent voters · D11 artifact drafted from September · D12 members' words stop at blackout, records/data at data cutoff · D13 bare date = end of day ET · D14 reusability (meeting as input, versioned profiles) · D15 December rehearsal · D16 dissent type (rate/guidance) and lean · D17 automated verification report · D18 video-only excluded · D19 Chair press conferences; 12-month floor below 4 items · D20 economy topics ranked first · D21 economy reach-back; max 2 off-topic · D22 Kashkari thin evidence · D23 owner topic calls · D24 "AI" not off-topic; macro terms = economy · D25 run packets (briefing + digest) · D26 run counts (superseded by D34) · D27 stance/conclusion-first digests, conditionals whole, runs write own files · D28 market-expectations section; score votes on the actual proposal · D29 one call per member with voting rule; second call only if unclear · D30 dissent likelihoods + Brier · D31 dissent baselines (majority; repeat dissenters) · D32 Chair "broadest support" (now comparison only) · D33 **official Chair rule: majority of preferred policies, tie → Chair's preference; chosen after October, December is the clean test** · D34 runs: stored batch outputs = backtest run 1 + one fresh committee run each for Sep/Oct; December 2 early + 3 final.

## Known limitations (SPEC §10)
Logan Oct (false dissent) and Cook Oct (missed dissent): speeches show preferences, not dissent thresholds; profiles deliberately unchanged. Profiles written with November knowledge (evidence before Sep 5 only). Non-dissenters' preferences unobservable. Dots: 12 voters vs ~18 participants (Sep median 3.875 vs actual 4.1). Batch 1 outputs lack D30 likelihoods (derived 10/50/90).

## Results
- **Pilot** (Hammack, Williams): full-item runs 8/8; digest-run-3 4/4 on actual proposal — [member-pilot.md](../tests/member-pilot.md).
- **Batch 1** 9/10, **batch 2** 8/10; all 12 members **21/24**; every miss an October dissent call — [batch1](../tests/batch1-results.md), [batch2](../tests/batch2-results.md).
- **D31 baselines:** "everyone with the majority" **22/24 beats the model** (21/24); repeat-dissenters 19/24; batch-2 Brier model 0.121 vs 0.095/0.111. Reported as is.
- **Chair:** D32 Sep ✓, Oct ✗ (+25 vs hold); D33 on stored first round Sep ✓, Oct ✓ (in-sample).
- **Statement writer:** precision 1.0, recall 0.5; word similarity 0.768 vs copy-last 0.644; no-news test unchanged.
- **Fresh September committee run** ([score.md](../results/2026-09-16/run-1/score.md)): +25, 12–0, no dissenters ✓; Brier 0.012 (baselines 0.028/0.065); D33 was a **6–6 tie broken by Warsh**; dots 3.875 vs 4.1. **987,184 tokens** (12 × ~77k + statement 67k; Chair computed, 0 second calls).

## Next steps, in order
1. Owner: close #6 and #7; decide on the fresh **October** committee run (D34), following [meeting-runner](../.claude/skills/meeting-runner/SKILL.md) with `--allow-unfrozen` and `--kind=backtest`; ask before running.
2. **After Nov 18** (October minutes): `collect_fed_records.py 2026-12-09-early --refresh` and `-final`; owner ticks December roster boxes in [spot-checks.md](../tests/spot-checks.md).
3. #11 template and validator; owner enters pricing. #12: memorization probe; commit scoring before Dec 9.
4. #10 artifact draft from the September run. #13 rehearsal (ask before its committee run).
5. **On/after Nov 27/28:** `collect_speeches.py … --refresh` and `collect_econ_data.py 2026-12-09-early`, `build_digests.py`, owner freezes early; 2 early runs.
6. **Dec 7–8:** econ final, digests, owner freezes final, 3 final runs, **commit and push before 2 p.m. ET Dec 9**; then score, artifact, submit by Dec 11.

## What a new session would get wrong
- **Leakage:** never use a meeting's outcome in its own run, profile, or digest. Actual outcomes come only from *later* snapshots (`score_*` scripts do this). Profiles must cite evidence before Sep 5 (`build_member_skills.py` enforces it).
- **Don't revise Logan, Cook, or D33 to fit backtests;** December is the clean test.
- **Runs:** one subagent per packet, which writes its own files; never transcribe. Packets come from `build_run_packet.py` / `runner.py`. Ask before any full-committee run (about 1M tokens each).
- **No snapshot is frozen.** Freezing is the owner's call; backtests need `--allow-unfrozen`.
- **FRED key** lives in `.env` (git-ignored): never print it; run `git status` before every commit.
- **The `data/.cache/` folder** isn't committed. Checks refetch pages if it's missing; press-conference PDFs need macOS (`scripts/tools/pdf_text.swift`).
- **Data quirks:** 2026 statements don't list yes-voters (roster comes from the minutes); October 2025 CPI and unemployment are missing (shutdown), so derived values are matched by date; the December roster is the September fallback until the October minutes; December speeches run only through Nov 12.
- **Python 3.9:** no nested same-quote f-strings, no variable-width look-behind.
- **Every collector rewrites** [verification-report.md](../tests/verification-report.md); "needs you" items are the owner's.
