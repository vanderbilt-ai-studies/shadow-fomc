# Handoff — Shadow FOMC (as of 2026-11-15, after the memorization probe and the #10 draft)

Read first: [CLAUDE.md](../CLAUDE.md) (agent rules, commands), [SPEC.md](../SPEC.md) (§9 decisions, §10 limitations), [README](../README.md) "Run the next meeting". The owner approves issues, decisions, freezes, and writes judgments (record them word for word).

## Issues
| # | State | Where it stands |
| --- | --- | --- |
| 1, 2, 3, 5 | closed | Snapshots, Fed records, speeches, pilot |
| 4 | open | Econ data built; **December snapshots provisional** until Nov 27 / Dec 7 reruns; last criterion (early vs final diff) pending |
| 6, 7 | closed | Batch 1 and 2 approved by owner (reviews in the results files); closed 2026-11-15 |
| 8 | open | Statement writer built and tested ([results](../tests/chair-and-statement-results.md)) |
| 9 | open | Runner built; fresh September and **October** committee runs done (AC11: same runner/skills/profiles, only new scripts added between them) |
| 10 | open | **First draft built** (local, unpublished): `artifact/index.html` + `artifact/data.js` from `scripts/build_artifact_data.py`; mock-December check passed (page unchanged, December filled); screenshots in `tests/artifact-screenshots/`. Not published (needs owner OK) |
| 11 | closed | `data/market-pricing.csv` + `scripts/market_pricing.py validate`; **Sep and Oct rows entered** (owner's sources, FedWatch via news articles); December still to enter |
| 12 | open | Committee scorer + D31 baselines + market baseline built; **memorization probe done** ([results](../results/memorization-probe/README.md)): no recall of Sep/Oct, January control recalled exactly. Still open: separate rate/guidance dissent precision/recall (D16), perfect-score self-check, copy-last hand check, December side-by-side report; criteria must be committed before Dec 9 |
| 13 | open | Rehearsal not started; holds all December rerun steps (see its comments) |

## Decisions (full text in SPEC §9)
D1 skills hold reasoning, snapshot holds dated evidence · D2 market pricing by hand (WIRP, FedWatch fallback) · D3 statement score: same sentences changed, then word similarity · D4 repeat runs (superseded by D26, D34) · D5 December is the headline; backtests flagged for memorization · D6 two December data freezes (Nov 28, Dec 7) · D7 speeches: 6 months, 10 per member, plus dissent statements · D8 nine FRED series · D9 skills in batches of 5 · D10 pilot = most divergent voters · D11 artifact drafted from September · D12 members' words stop at blackout, records/data at data cutoff · D13 bare date = end of day ET · D14 reusability (meeting as input, versioned profiles) · D15 December rehearsal · D16 dissent type (rate/guidance) and lean · D17 automated verification report · D18 video-only excluded · D19 Chair press conferences; 12-month floor below 4 items · D20 economy topics ranked first · D21 economy reach-back; max 2 off-topic · D22 Kashkari thin evidence · D23 owner topic calls · D24 "AI" not off-topic; macro terms = economy · D25 run packets (briefing + digest) · D26 run counts (superseded by D34) · D27 stance/conclusion-first digests, conditionals whole, runs write own files · D28 market-expectations section; score votes on the actual proposal · D29 one call per member with voting rule; second call only if unclear · D30 dissent likelihoods + Brier · D31 dissent baselines (majority; repeat dissenters) · D32 Chair "broadest support" (now comparison only) · D33 **official Chair rule: majority of preferred policies, tie → Chair's preference; chosen after October, December is the clean test** · D34 runs: stored batch outputs = backtest run 1 + one fresh committee run each for Sep/Oct; December 2 early + 3 final · D35 **official prediction for repeated runs pools all runs' first-round preferred policies** (pooled majority, Chair breaks exact ties, dissenters = mean likelihood > 50%; pooled split reported; 2 final December runs acceptable fallback) — pre-registered 2026-11-15, `scripts/pool_runs.py`. · D36 **split-Chair tie in a D35 pooled vote → higher market-implied probability as of the snapshot's data cutoff; no pricing row → no change** (pre-registered 2026-11-15; equal market probabilities → no change, owner confirmed).

## Known limitations (SPEC §10)
Logan Oct (false dissent) and Cook Oct (missed dissent): speeches show preferences, not dissent thresholds; profiles deliberately unchanged. Profiles written with November knowledge (evidence before Sep 5 only). Non-dissenters' preferences unobservable. Dots: 12 voters vs ~18 participants (Sep median 3.875 vs actual 4.1). Batch 1 outputs lack D30 likelihoods (derived 10/50/90).

## Results
- **Pilot** (Hammack, Williams): full-item runs 8/8; digest-run-3 4/4 on actual proposal — [member-pilot.md](../tests/member-pilot.md).
- **Batch 1** 9/10, **batch 2** 8/10; all 12 members **21/24**; every miss an October dissent call — [batch1](../tests/batch1-results.md), [batch2](../tests/batch2-results.md).
- **Memorization probe** (fresh input-free call per meeting, same model): January 2026 control recalled exactly (hold, 10–2, Miran and Waller; "recall", 70). September and October: self-reported guesses (confidence 10) of a 25 bp **cut**, wrong on every item → **no recall detected**; backtests keep the D5 flag, scores not adjusted. 171k tokens.
- **Rate decision vs. market baseline:** the model's official call and the market's most likely outcome agree and are both right at both backtests, so the backtests don't show the model adding anything over market pricing on the rate decision.
- **D31 baselines:** "everyone with the majority" **22/24 beats the model** (21/24); repeat-dissenters 19/24; batch-2 Brier model 0.121 vs 0.095/0.111. Reported as is.
- **Chair:** D32 Sep ✓, Oct ✗ (+25 vs hold); D33 on stored first round Sep ✓, Oct ✓ (in-sample).
- **Statement writer:** precision 1.0, recall 0.5; word similarity 0.768 vs copy-last 0.644; no-news test unchanged.
- **Snapshots:** September **frozen** 2026-11-15 (sha256 376a96e4…, same hash the fresh September run used). October, December unfrozen (October waits for the Nov 18 minutes).
- **Fresh September committee run** ([score.md](../results/2026-09-16/run-1/score.md)): +25, 12–0, no dissenters ✓; Brier 0.012 (baselines 0.028/0.065); D33 was a **6–6 tie broken by Warsh**; market baseline (D2, FedWatch via 247 Wall St, as of Sep 14) +25 ✓ at 90.7%; dots 3.875 vs 4.1. **987,184 tokens** (12 × ~77k + statement 67k; Chair computed, 0 second calls). **D35 pooled** (stored + fresh): 14 +25 vs 10 hold → +25 ✓, no dissenters ✓ ([pooled](../results/2026-09-16/pooled-d35.md)).
- **Fresh October committee run** ([score.md](../results/2026-10-28/run-1/score.md)): D33 hold ✓ (8 hold vs 4 +25, absolute majority); D32 +25 ✗; market baseline (D2) hold ✓ at 83% (FedWatch via Norada, as of Oct 20, **stale: 6 days before the data cutoff**; Kalshi Oct 26 close ~91.5% hold is a cross-check only); 10–2 with Hammack ✓ and Logan ✗ (Cook missed) — the same two misses as the stored round; member votes 10/12 = both baselines; Brier 0.134 vs 0.139/0.141; statement similarity 0.883 vs copy-last 0.77, changed sentences 1.0/0.75. 2 second calls (Hammack, Kashkari). **1,206,311 tokens**. **D35 pooled** (stored + fresh): 15 hold vs 9 +25 → hold ✓; dissenters Logan 75, Hammack 72.5 → 1 of 2 right, 1 false ([pooled](../results/2026-10-28/pooled-d35.md)).

## Next steps, in order
1. Owner: enter December market pricing in `data/market-pricing.csv` (as of Nov 27 for the early D36 tie-break, Dec 8 for the D2 baseline), then `python3 scripts/market_pricing.py validate`. Review the #10 page draft (`python3 -m http.server 8765 --directory artifact`) and decide whether/where to publish it.
2. **After Nov 18** (October minutes): `collect_fed_records.py 2026-12-09-early --refresh` and `-final`; owner ticks December roster boxes in [spot-checks.md](../tests/spot-checks.md); owner decides whether to freeze October.
3. #12 remaining criteria (D16 rate/guidance dissent scoring, perfect-score self-check, copy-last hand check, December side-by-side report); commit scoring before Dec 9.
4. #10: final write-up text; on Dec 9 run `build_artifact_data.py` after the December runs. #13 rehearsal (ask before its committee run).
5. **On/after Nov 27/28:** `collect_speeches.py … --refresh` and `collect_econ_data.py 2026-12-09-early`, `build_digests.py`, owner freezes early; 2 early runs.
6. **Dec 7–8:** econ final, digests, owner freezes final, 3 final runs (2 acceptable, D35), `pool_runs.py` for early and final, **commit and push before 2 p.m. ET Dec 9**; then score, artifact, submit by Dec 11.

## What a new session would get wrong
- **Leakage:** never use a meeting's outcome in its own run, profile, or digest. Actual outcomes come only from *later* snapshots (`score_*` scripts do this). Profiles must cite evidence before Sep 5 (`build_member_skills.py` enforces it).
- **Don't revise Logan, Cook, or D33 to fit backtests;** December is the clean test.
- **Runs:** one subagent per packet, which writes its own files; never transcribe. Packets come from `build_run_packet.py` / `runner.py`. Ask before any full-committee run (about 1M tokens each).
- **Only September is frozen** (never edit it). Freezing is the owner's call; October and December runs need `--allow-unfrozen` until frozen.
- **Two pricing lookups:** the D2 scoring baseline uses the latest row before the decision day (`market_pricing.latest`); the D36 tie-break uses only rows as of the snapshot's data cutoff (`market_pricing.for_snapshot`). Don't swap them: the tie-break must not see pricing the run couldn't have seen.
- **Official prediction for repeated runs is D35** (`pool_runs.py` over every run's `chair/runs.json`), not any single run's D33. Pooling uses first-round outputs only (second calls don't enter it).
- **FRED key** lives in `.env` (git-ignored): never print it; run `git status` before every commit.
- **The `data/.cache/` folder** isn't committed. Checks refetch pages if it's missing; press-conference PDFs need macOS (`scripts/tools/pdf_text.swift`).
- **Data quirks:** 2026 statements don't list yes-voters (roster comes from the minutes); October 2025 CPI and unemployment are missing (shutdown), so derived values are matched by date; the December roster is the September fallback until the October minutes; December speeches run only through Nov 12.
- **Python 3.9:** no nested same-quote f-strings, no variable-width look-behind.
- **The page is data-only:** never edit `artifact/index.html` to add a meeting; rerun `scripts/build_artifact_data.py`. Opening `index.html` as a file in the app's browser pane doesn't load `data.js`; serve the folder (`.claude/launch.json` config `artifact`, or `http.server`). A mock-December test folder must stay outside `results/` and must never be committed; regenerate `data.js` from `results/` after any mock test (check: `grep -c '"mock": true' artifact/data.js` is 0).
- **Every collector rewrites** [verification-report.md](../tests/verification-report.md); "needs you" items are the owner's.
