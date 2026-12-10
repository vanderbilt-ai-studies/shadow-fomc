# Shadow FOMC — Specification

*Status (2026-12-10): **decisions D1–D54 recorded** (§9; D52 reserved for #25's proposal); evaluation standards set in §6a (D43,
approved 2026-11-29). September and October backtests scored; December early prediction committed
(raise_25, Nov 29); final December snapshot frozen Dec 7 and the official D35 prediction from 3 final runs
committed Dec 8 (raise_25, 12–0, e9d32a9); scored Dec 9 (the Fed did the same; verdict in docs/WRITEUP.md, standards unchanged); peer trial (E9) met Dec 9 on trial 3, trials 1–2 kept (`tests/peer-trial.md`). §7a maps every test and evaluation to what, how and why (Dec 10 consult). Every revision cites its issue, result, or decision. Former **CHECK**
items are now marked **Checked** with their evidence.*

## 1. User need

People who follow Fed policy see market pricing for the rate but no reasoned view of who will
dissent, how the statement will change, or where the dots will land. Shadow FOMC produces that
view for each meeting, shows its reasoning, and scores itself against what actually happened,
so the track record is visible.

## 2. Scope

| | In scope | Stretch | Out of scope (for now) |
| --- | --- | --- | --- |
| Participants | The 12 voting members at each meeting | The 7 non-voting participants | — |
| Meetings | **Dec 8–9, 2026** (live: early and final runs); backtests of **September 15–16** and **October 27–28, 2026** | One more 2026 meeting, then the rest | Earlier years |
| Outputs | Vote, dissents, edited statement, dots, reasoning | Press conference Q&A | Minutes |
| Running | Claude Code on my course Teams seat, started by me | — | Scheduled API runs (later upgrade, with a spending cap) |

Meeting dates confirmed against the Fed's calendar on 2026-11-12. Only September (and December)
include a Summary of Economic Projections, so the dots backtest is a single meeting.

## 3. Components

| Component | Form | Does |
| --- | --- | --- |
| Collection scripts | `scripts/` | Pull Fed communication, economic data, and prior statements/SEPs into a dated snapshot per meeting |
| Member skills (×12) | `.claude/skills/member-<name>/` | Speak as one participant in each round, vote, explain any dissent, submit dots |
| Meeting runner | `.claude/skills/meeting-runner/` | Runs the rounds in order and records everything |
| Statement writer | `.claude/skills/statement-writer/` | Edits the previous statement to match the meeting's outcome |
| Scorer | `scripts/` + `.claude/skills/scorer/` | Compares a prediction and the baselines with the actual outcome |
| Final artifact | Interactive page | Summarizes the project, December prediction vs. outcome, backtests, limits |

### Reusability (D14)

Shadow FOMC is meant to be rerun every meeting, so **nothing may be tied to the December 2026
meeting**:

- Every script and skill takes the meeting (snapshot name) as input. Meeting dates live only in
  `data/meetings.json`, added with `scripts/snapshot.py add-meeting`; scripts contain no
  hardcoded meeting dates (a test checks this).
- The roster is looked up per meeting from Fed sources, never a fixed list.
- **Member reasoning profiles are versioned.** Each profile records `profile_version` (the date
  it was written or revised) and `evidence_through` (the latest source it draws on). Every run
  records the profile versions it used in `run.json`. Profiles are refreshed when a member's
  views shift or a new member joins; earlier versions stay in git history.
- The steps to run a new meeting are kept current in `docs/RUN-NEXT-MEETING.md` (moved from the README
  on 2026-12-10, #30); each issue updates the step it adds.

## 4. Inputs and cutoffs

Every meeting gets a snapshot in `data/snapshots/<meeting-date>[-<variant>]/` with a
`manifest.json` listing each item's source URL, publication date/time, and retrieval time.

- **Fed communication cutoff:** the start of that meeting's blackout (midnight ET on the second
  Saturday before the meeting). Speeches, testimony, interviews, and press conference remarks
  published after the cutoff are excluded. For December 2026: **November 28**.
- **Economic data cutoff:** 11:59 p.m. ET on the night before the meeting begins.
- **December has two snapshots (D6):**

  | Snapshot | Fed communication cutoff | Economic data cutoff |
  | --- | --- | --- |
  | `2026-12-09-early` | November 28 | November 28 |
  | `2026-12-09-final` | November 28 | December 7 (includes the early-December jobs report) |

- **Which cutoff applies (D12):** members' own words — speeches, testimony, interviews, press
  conference remarks, dissent statements — stop at the Fed-communication cutoff. Official records
  — statements, implementation notes, SEPs, minutes, vote records, rosters — and economic data
  follow the data cutoff.
- **Dates without a time (D13):** a bare date counts as 11:59:59 p.m. ET that day. So a speech
  dated the Friday before a blackout is included and one dated the blackout Saturday is excluded.
- **Speeches and testimony (D7):** for each voting member, items from the 6 months before the
  Fed-communication cutoff, capped at the 10 most recent, plus all of that member's dissent
  statements. Video-only items are excluded (D18); the Chair's press conferences are added and a member
  with fewer than 4 items gets a 12-month window (D19); monetary-policy items rank first (D20),
  reaching back up to 12 months before any off-topic item is used, and off-topic items fill at most
  2 slots (D21).
  Every inclusion and exclusion is logged in `data/collection-logs/<snapshot>-speeches.json`.
- **Economic data series (D8):** unemployment rate, payrolls, CPI and core CPI, PCE and core PCE
  inflation, real GDP, average hourly earnings, and the 10-year Treasury yield.
- **Data as it was known then.** Backtests use economic data **as first released** (vintage
  data, e.g. ALFRED), not today's revised numbers. **Checked:** all nine series have ALFRED
  vintages (#4, `scripts/collect_econ_data.py`); an independent check re-derives each value from
  ALFRED's full revision history (`scripts/checks/econ_data.py`), and it found a real bug once (a
  cached history flagged the correct Nov 25 GDP estimate, fixed in 93f781c).
- **Previous statement and SEP:** the most recent ones before the meeting.
- **Roster:** the collection script records which members vote at that meeting from Fed
  sources. Membership changed during 2026, so the roster is per meeting, not fixed. A vacant
  seat or an alternate voting is recorded as such. **Checked:** rosters are re-derived
  automatically (D17) and ticked by hand in `tests/spot-checks.md`; the December roster was also
  checked against the Fed's FOMC page (updated Nov 18) and press releases (94547b8).
- **Frozen snapshots are immutable.** After freezing, the script writes a hash of the snapshot;
  a run refuses to start if the hash doesn't match.

### Sources: why each was chosen, what was checked, known gaps (#16)

| Source | Why this one | One thing checked | Known gaps or conflicts |
| --- | --- | --- | --- |
| federalreserve.gov (statements, minutes, SEPs, vote records, rosters, speeches, testimony, press conferences) | The primary record; every claim about what the Fed said or did comes from it | Vote counts re-derived against dissenter names and rosters for 8 meetings; dissent lists cross-checked against outside reporting (`tests/spot-checks.md`, `tests/verification-report.md`) | Press conferences are PDF only (extracted with macOS PDFKit); video-only remarks excluded (D18); Kashkari and Powell have thin recent evidence (D22) |
| ALFRED / FRED (St. Louis Fed) | The only free source of economic data *as first released*, which the cutoffs require (D8) | Each latest value matches the vintage in effect on the as-of date, from a separate full-history query; CPI 12-month changes re-derived by calendar date after the October 2025 shutdown gap | Series missing observations before Nov 2025 for some windows (reported as INFO); the GDP vintage check was itself wrong once (cache), found and fixed |
| CME FedWatch probabilities, as reported in dated news articles (D2 fallback) | Bloomberg WIRP isn't available to me; FedWatch is the standard public read of futures pricing | Every row carries its article, date and URL and passes `market_pricing.py validate` (AC10) | No article gives a dated outcome split on the exact day needed: October's row is 6 days stale; the early December row (Nov 25) is undated within the article and conflicts slightly with other reports (98.1% vs 99.4% vs 100%); all marked STALE |
| The model's own knowledge | Used only for reasoning style, never as evidence | Memorization probe with a January 2026 control (D5, #12) | Profiles were written in November with hindsight (§4, §10) — an assumption risk, not a source |

### Member skills and evidence (D1)

**Member skills read dated evidence from the snapshot, not from their SKILL.md.** A member
skill holds how to reason as that person — stance, what they weigh, how they have dissented —
while dated speeches and quotes come from the snapshot, so a backtest can't see later speeches.

**Known limitation:** the reasoning profiles were written in November 2026, with knowledge of
how each member's views developed through the fall. For the September and October backtests,
a profile may carry hindsight even though its evidence is cut off correctly. Results report
this limitation.

### Market pricing (D2)

Pre-meeting market probabilities for each outcome are **recorded by hand** in
`data/market-pricing.csv`:

- **Primary source:** Bloomberg WIRP, as of the day before the meeting.
- **Fallback:** a dated news article citing CME FedWatch probabilities.
- **Every number records its source** (WIRP or the article's publication, date, and URL) and
  the date it reflects. A row without a source fails validation.
- Only the probabilities are stored — no screenshots or exports of Bloomberg screens.
- The early December run is scored against the same day-before baseline, which saw more data
  than the run did; results note this.

## 5. Meeting run

Input: one frozen snapshot. Output: `results/<snapshot-name>/run-<n>/`.

1. **Economy go-round** — each member gives their read of the data, citing snapshot items.
2. **Policy go-round** — each member states a preferred action and why.
3. **Chair's proposal** — the Chair's member skill proposes a decision and the key statement
   changes.
4. **Vote** — each voting member votes yes or no; a no includes the preferred action.
5. **Dissents** — each dissenter writes a short dissent statement.
6. **Statement** — the statement writer edits the previous statement.
7. **Dots** — each member submits a rate for every horizon in the latest SEP (SEP meetings only).

Files written:

| File | Contents |
| --- | --- |
| `prediction.json` | Decision (target range), vote by member, dissents with **type** (rate/guidance) and **lean** (hawkish/dovish), dots by member and horizon, median dots |
| `statement.md` | New statement text |
| `statement.diff` | Diff against the previous statement |
| `transcript.md` | All rounds, with cited snapshot items |
| `run.json` | Snapshot name and hash, code version (git commit), each member's `profile_version`, date/time of the run, and whether it is a prediction or a rehearsal |

Every output carries the line *"Simulation — not statements by Federal Reserve officials."*

### Repeat runs (D4)

Model output varies, so every run is kept, including bad ones.

| Snapshot | Runs |
| --- | --- |
| September, October backtests | stored batch outputs as run 1 + 1 fresh committee run each (D34) |
| December (early) | 2 (D34) |
| December (final) | 3 (D34); 2 acceptable if usage limits prevent 3 (D35) |

The official prediction for any snapshot with repeated runs pools all runs' first-round preferred policies (D35).

## 6. Scoring

| Output | Simulation metric | Baseline |
| --- | --- | --- |
| Rate | Correct target range (yes/no) | Market pricing's most likely outcome |
| Dissents | Scored **separately for rate and guidance dissents** (D16): which voters dissented and with which lean (precision and recall for each type) | No dissents; last meeting's dissenters (by type) |
| Statement | **Primary:** did it change the same sentences the Fed changed (precision and recall over sentences). **Secondary:** word similarity to the actual statement (D3) | Copy the last statement unchanged |
| Dots | Median error at each horizon | Repeat the last SEP's medians |

- **Across repeat runs:** the scorer reports each run and the spread across runs, not only the
  best one.
- **Pooled official prediction (D35):** `scripts/pool_runs.py` pools all runs' first-round preferred
  policies and reports the pooled split, the official decision, and dissenters by mean likelihood.
- **12-member dots caveat:** the real plot has one anonymous dot per participant who submits (18 in September 2026). Until non-voters are added,
  the scorer reports the 12-member median next to the real median and labels the comparison as
  partial, with the SEP's actual participant count (D38).
- **Criteria are frozen before December 9.** The scorer and its metrics are committed before
  the decision and not changed to fit the result. Any later correction is recorded with the
  original kept.

### Reporting and memorization (D5)

- **December is the headline result**, reported on its own (early and final runs side by side).
- **Backtests are supporting evidence**, reported separately and flagged for possible
  memorization.
- **Memorization probe:** for each backtest meeting, a fresh session with no inputs is asked to
  recall the outcome. Probe results are reported beside backtest results.
- **Checked:** the model in use reports a June 2026 training cutoff, so both backtest meetings
  fall after it; the memorization probe found no recall of September or October and exact recall
  of a January 2026 control ([probe](results/memorization-probe/README.md)). There is no
  pre-cutoff meeting in scope to compare against.

## 6a. Evaluation (D43, #15)

Written 2026-11-29, after the two early December runs (which reveal no outcome) and **before the
final runs (Dec 7–8) and the decision (Dec 9)**. September and October were already scored when
these standards were written, so their rows below are labeled *after the fact*; December is the
test these standards are set for.

### The seven questions

1. **Who it's for.** People who follow Fed policy (students, analysts, journalists) and already see
   market pricing for the rate decision, but have no reasoned, checkable view of the rest of the
   meeting. Secondarily, me as the builder, deciding whether a member-by-member simulation is worth
   running every meeting.
2. **What it should do.** Before each meeting, from public information dated before the cutoffs,
   predict the decision, each voter's vote and any dissent (with type and lean), the edits to the
   statement, and (at SEP meetings) the voters' dots; show the reasoning with sources; then score
   itself against what happened and against simple baselines.
3. **A good result.** The rate call matches the decision; the dissenters named are the ones who
   dissent, with the right lean; the statement changes the sentences the Fed changed; all of it
   published before 2 p.m. ET on the decision day from a frozen snapshot, at a cost my seat can carry.
4. **Good enough.** The standards in the table below: the integrity gates pass, the rate call is
   right, and at least one of the outputs the market doesn't price (dissents/votes, statement)
   meets its standard *against its baseline*.
5. **What I look at and compare with.** `results/<meeting>/run-<n>/score.md`, the pooled
   `pooled-d35.md`, and `scripts/december_report.py` output, each against the baselines in §6:
   market pricing and no change (rate), everyone-with-the-majority and last meeting's dissenters
   (votes, dissents), copy the last statement (statement), repeat the last SEP's medians (dots).
6. **A result that looks good but isn't.** A correct rate call when futures put 90%+ on that outcome:
   it shows parity with the market, not added value. A 12–0 vote that matches the actual 12–0: the
   majority baseline gets it right too. A high statement word similarity: copying the last statement
   already scores 0.64–0.88.
7. **A score that could mislead.** Member-vote accuracy and Brier are low-variance when nobody is
   near a dissent (everyone at 2–8% and nobody dissenting scores almost perfectly). The backtest
   scores may be flattered by hindsight (profiles written in November; D33 chosen after October).
   The dots median compares 12 voters with ~18 participants (D38). Two backtest meetings and one
   live meeting are a very small sample.

### Criteria and standards

Grader "code" = `scripts/score_committee.py` / `scripts/pool_runs.py` / `scripts/verify_snapshot.py`
as committed before Dec 7; "person" = me (or a named reader), recorded in `tests/`. The December
standard applies to the **official final prediction** (D35 pooled final runs; D36 tie-break); the
early prediction is reported beside it, not scored against the standards.

| ID | Criterion (source) | Grader | Baseline | Standard (pass if…) |
| --- | --- | --- | --- | --- |
| E1 | **Gate: no hindsight in the inputs** (the thing itself: a forecast must not see the future) | code (`verify_snapshot.py`, freeze hash) + person (`tests/spot-checks.md`) | — | Both December snapshots frozen; every run's `run.json` hash matches its frozen snapshot; verification 0 failed, 0 need-you; no item dated after its cutoff (AC1, AC2) |
| E2 | **Gate: published before the decision** (users: a prediction made after the fact is worthless) | code (git: commit pushed to GitHub) | — | Every December run and the official prediction pushed before 2 p.m. ET Dec 9 (AC8) |
| E3 | **Rate decision right** (users: the decision is what people act on) | code | market's most likely outcome (Dec 8 row); no change | Official prediction names the actual target range. Read as parity, not added value, when the market had ≥90% on the same outcome |
| E4 | **Dissents and votes right** (users and expert Fed-watchers: who dissents, which way, is the part markets don't price) | code | everyone votes with the majority; last meeting's dissenters dissent again (D31) | Rate dissents (voter + lean): if any occur, recall ≥ 0.5 with at most 1 false dissenter; if none occur, at most 1 predicted. **And** member votes right on the actual proposal ≥ the best baseline, **and** dissent Brier < the best baseline's (mean over final runs) |
| E5 | **Statement edits right** (expert: Fed-watchers read the changed sentences) | code (D3) | copy the last statement | Changed-sentence precision ≥ 0.67 **and** recall ≥ 0.5, **and** word similarity > copy-last's |
| E6 | **Dots close** (the thing itself: an SEP meeting's output) | code | repeat the last SEP's medians | Mean absolute error of the 12-voter median over the current year, the next two and the longer run ≤ the baseline's, **and** current-year median within 0.25 of actual. Always reported as partial (D38) |
| E7 | **Cost and timing** (user: runs use my seat's limits; prediction must be ready in the blackout week) | code (`tokens.json`) | — | Each committee run ≤ 1.3M tokens; at least 2 final runs (3 planned, D35) completed by Dec 8 |
| E8 | **Reasoning grounded** (expert: a view is only checkable if its sources are real) | code (AC3) + model (D44; before D44: code + person) + person | — | 100% of citations resolve to snapshot items; in each final run I read 3 randomly chosen members and each states a policy view consistent with the quotes it cites (recorded in `tests/`) |
| E9 | **A reader can understand the result** (users) | person (peer trial, AC9) | — | One reader who doesn't follow the Fed, unaided, states within 5 minutes the December prediction, the actual decision, and whether it beat the market and no-change baselines; recorded in `tests/peer-trial.md` |

**Amendment to E8 (D44, #17; approved by the owner 2026-11-29, "Approve D44 and D45").** Grader
becomes code (AC3) + **model** + person (before D44 it was code + person). The model grader (`scripts/grade_reasoning.py`,
`.claude/skills/reasoning-grader/`) grades every member's economy view and preferred policy against
the evidence lines it cites, from the packet that member saw; it runs on a different model from the
members and each batch carries planted mismatches it must catch, or the batch is not trusted. It is
reported beside the standard; **the pass standard is unchanged** (the person check decides E8). Its
agreement with my person marks is reported in `tests/reasoning-grader-calibration.md`. Early runs
(attempt 2, the one that counts): planted mismatches caught 4/4 and 4/4; 12/12 members consistent in
both runs; preferred policy "supported" for 8/12 and 6/12, "partly" for the rest (mostly reasons
taken from the member's profile that the cited lines don't show). Cost 376,586 tokens for both runs
(attempt 1, superseded and kept: 478,937).

**Weighing for the verdict.** E1 and E2 are gates: if either fails, December is not reported as a
clean prediction. E4 and E5 carry the project's claim, because the market already prices the rate:
the verdict is "adds value over the baselines" only if E3 passes and E4 or E5 passes; "matches the
market, no added value shown" if E3 passes and neither does. E6 is reported but weighs least (partial
comparison, one meeting). E7 is pass/fail on practicality. Repeat runs (D34, D35) show spread; if the
final runs disagree, the verdict says so and cites the pooled split.

**Added comparison: a plain-model baseline, every meeting (D50, #26; approved by the owner 2026-12-08, "approve both but
i dont want this to just be for january but all in the future").** Before each decision, one call to the same model the
members run on reads the same inputs (the snapshot's shared briefing and every voter's digest) with no member skills, no
Chair rule and no second calls. It predicts the decision, each voter's vote and dissent likelihood, the dissents and the
statement (`scripts/plain_baseline.py`; outputs in `results/<snapshot>/plain-baseline/`, committed with the runs). It is
scored on E3–E5 beside the committee and the simple baselines. The verdict says the committee adds something over the
plain model only where it beats it on the same criterion. The E1–E9 standards are unchanged. Dots are not covered. Recorded
2026-12-08, before the December decision.

**Reading ties (D51, #27; same approval).** Where a standard passes on equality with a baseline (E4: member votes "≥ the
best baseline"; E6: error "≤ the baseline's"), a pass that rests only on a tie is reported as **parity, not added value**,
in the verdict and on the page. This matches E3's existing parity reading. The pass marks above stay word for word.
Applies to every meeting from December 2026 on; recorded 2026-12-08, before the December decision.

**Stricter votes standard from January 2027 (D53, #33; approved by the owner 2026-12-10).** From January 2027, E4's member-votes
part passes only if the committee *beats* the best baseline (strictly more votes right); a tie fails. December 2026 and the backtests
keep the D43 wording above and their results stand.

### Backtests against these standards (after the fact)

| | September (fresh run) | October (fresh run) |
| --- | --- | --- |
| E3 rate | pass (+25; market 90.7% on it, so parity) | pass (hold; market 83%) |
| E4 dissents and votes | pass: none predicted, none occurred; votes 12/12 = best baseline 12/12; Brier 0.012 < 0.028 | pass (narrowly): recall 0.5 (Hammack), 1 false (Logan), Cook missed; votes 10/12 = best 10/12; Brier 0.134 < 0.139 |
| E5 statement | pass: precision 1.0, recall 0.5; similarity 0.768 > 0.644 | pass: precision 1.0, recall 0.75; similarity 0.883 > 0.77 |
| E6 dots | **fail**: mean error 0.356 vs baseline 0.350; 2026 within 0.225 | no SEP |
| E7 cost | pass: 987,184 tokens | pass: 1,206,311 tokens |

These pass marks are weak evidence: the standards were written after these results and the votes
standard is met by ties on member votes. They are recorded so December can be read against them.

## 7. Acceptance criteria and tests

| ID | Criterion | How it's tested | Status and evidence |
| --- | --- | --- | --- |
| AC1 | No snapshot item is dated after its cutoff | Script check on every manifest; **check the check** by adding a deliberately late item and confirming it's rejected | Met: `tests/test_snapshot.py` (`test_deliberately_late_speech_is_rejected_and_named`, `test_exact_cutoff_boundary`); every snapshot in `tests/verification-report.md` |
| AC2 | Roster, previous statement, and dissent history are correct | `scripts/verify_snapshot.py` runs after every collector and writes `tests/verification-report.md` (D17); I skim it. Anything automation can't cover stays as a box in `tests/spot-checks.md` | Met: `tests/verification-report.md` (frozen snapshots 0 failed); boxes in `tests/spot-checks.md` |
| AC3 | Each member's statements cite snapshot items that exist | Script check that every citation resolves to a manifest entry | Met: `tests/test_member_skills.py`, `tests/test_artifact_data.py::test_every_citation_resolves_to_a_source_url`; digest quote check in the verification report |
| AC4 | Members differ in sensible ways | One past meeting, same inputs: members with a known hawkish/dovish record lean that way; I judge and record the result | Met (owner judgment): [`tests/member-pilot.md#ac4-judgment-owner`](tests/member-pilot.md#ac4-judgment-owner) |
| AC5 | One past meeting runs end to end and writes every file in §5 | Run it; check file presence and that `prediction.json` validates against its schema | Met: `results/2026-09-16/run-1/`, `results/2026-10-28/run-1/`; `tests/test_runner.py` |
| AC6 | The statement is an edit of the previous one, not a rewrite | Diff is produced; unchanged sentences stay word-for-word | Met: each run's `statement.diff` and "statement check: pass"; `tests/chair-and-statement-results.md` |
| AC7 | The scorer is correct | Scoring the actual outcome as a prediction gives a perfect score; scoring the copy-last baseline matches a hand calculation for one meeting | Met: `tests/test_score_committee.py` (actual-as-prediction scores perfectly); `tests/copy-last-hand-check.md` |
| AC8 | Both December runs are published before the decision | Commits pushed to GitHub before 2 p.m. ET on December 9, each from a snapshot whose hash matches its frozen one | Early runs pushed Nov 29 (4581cbe, 6d79e26); final runs and pooled prediction pushed Dec 8 (e9d32a9, code 941448a, snapshot hash in each `run.json`) |
| AC9 | The final artifact shows the December result, the backtests vs. baselines, and the limits | I review it against this list and have one other person try it | Met: fresh-reader check `tests/readability-check.md`; peer trial (E9) met Dec 9 on trial 3 (4 min 30 s, owner's call), trials 1–2 not passed and kept (`tests/peer-trial.md`); page shows the December result, backtests vs. baselines and limits (`docs/DEMO.md`, Dec 9 screens) |
| AC10 | Every market-pricing number has a recorded source | Validation script rejects a row with a missing source or date | Met: `tests/test_market_pricing.py`; `scripts/market_pricing.py validate` |
| AC11 | The pipeline works for a meeting other than the one it was built on (D14) | The October backtest runs with the code and skills built and checked on September, changing only the snapshot name; `run.json` for both shows the same code version (or any change between them is explained) | Met: October ran with Sept-built skills, snapshot name only changed; code bcafe40 (Sep) → 1ff6b9b (Oct) added only `market_pricing.py` and `pool_runs.py`, not the run path |
| AC12 | A December rehearsal finds problems before the real runs | A rehearsal snapshot frozen as of the rehearsal day runs through the pipeline; outputs are labeled *rehearsal* and are never scored or reported as a prediction | **Partly done, stage 2 skipped (D37):** stage 1 in `tests/rehearsal-20261115.md`; the Sep/Oct fresh runs exercised the full pipeline instead |

## 7a. How everything is tested and evaluated: what, how, why (#31)

*Added 2026-12-10 after the project consult, where the instructor asked that the spec cover all testing and evaluation, how and why (the note is quoted in #31).
A map, not new rules: each row points to where the detail lives (§4–§7, §9). Nothing here changes a standard or a result.*

The design follows four principles; every check below serves at least one:

1. **No hindsight.** A forecast that saw the future proves nothing, so inputs are dated, cut off and frozen before any run.
2. **No moving the goalposts.** Standards, scorer and past outputs are fixed before the results they judge, and code enforces it.
3. **Compare with the simplest alternative.** A right answer means little if a trivial guess gets it too, so every output is scored
   against baselines, including the same model with no committee (D50).
4. **People judge only what code can't.** Code checks what is exact, a model checks judgment at scale, a person checks the rest, and
   each grader is itself checked ("check the check").

### Layer 1: the software (245 automated tests)

**How:** `python3 -m unittest discover -s tests`. Offline: collectors are tested on saved Fed pages and synthetic rows, never the network
or a model. **Why:** every number in the project passes through these scripts, so a parsing or scoring bug would silently corrupt every
result. **Evidence:** the suite passes at tag `final-v3`; the bugs it caught are in the issues (for example #14's "12-0" vote parse,
#17's dropped quote lines).

| Area | Test files (tests) | What they check | Why |
| --- | --- | --- | --- |
| Inputs | `test_snapshot` (25), `test_fed_records` (11), `test_speeches` (22), `test_econ_data` (12), `test_market_pricing` (13), `test_verify` (14), `test_build_digests` (1), `test_secrets_env` (5) | Cutoffs, including a **deliberately late item that must be rejected** (AC1); freeze and verify hashes; parsing statements, minutes, SEPs, speeches and data with as-of dates; market rows need a source and date (AC10); the digest keeps stance sentences (D27); the FRED key is read from the environment or `.env` and never shown | Principle 1, and the inputs must be correct before anything built on them can be |
| Members and runs | `test_member_skills` (19), `test_runner` (9), `test_pool_runs` (8), `test_plain_baseline` (4), `test_check_profile_wording` (5) | The member-output checker rejects bad output; the Chair rule (D33), statement writer and runner on stored outputs; pooling repeat runs (D35, D36); the plain baseline gets the same inputs and is scored the same way; profile wording presented as cited is flagged, and the check must catch the December Warsh outputs (D54) | The pipeline must do exactly what §5 says, identically for every meeting (D14, AC11) |
| Scoring | `test_score_committee` (14), `test_grade_reasoning` (10) | Dissents scored by type and lean (D16); **the actual outcome scored as a prediction must be perfect, and the self-check must be able to fail** (AC7); the model grader's packets carry planted mismatches and keep the key out | A scorer that is wrong makes every verdict wrong (principle 2) |
| Integrity | `test_scorer_lock` (3), `test_past_results` (2) | The 9 scoring files match their fingerprint from the D43 commit (#18); every committed run output matches `tests/results-lock.json` | Principle 2, enforced by code rather than by promise: the agent improving predictions can't edit what scores them |
| Page and docs | `test_artifact_data` (47), `test_readme` (1), `test_results_index` (2), `test_next_meeting` (18) | The page is built only from `results/`; every citation resolves to a source URL (AC3); simulated vs. actual is labeled everywhere; README links exist; `results/INDEX.md` matches the runs; the run-the-next-meeting checklist | What a reader sees must match the files, and someone else must be able to run the next meeting |

### Layer 2: checks on every meeting's data

| Check | How | Why | Evidence |
| --- | --- | --- | --- |
| Automated verification (D17) | `scripts/verify_snapshot.py` runs after every collector: nothing past its cutoff, frozen hash still matches, per-source checks | Catches a bad or late input the day it arrives (E1) | `tests/verification-report.md` (December: 22 passed, 0 failed) |
| Owner spot checks | Boxes in `tests/spot-checks.md` for what code can't confirm (roster, Board changes) | A person confirms the facts automation can't (AC2) | Every December box ticked |
| Source health | `python3 scripts/next_meeting.py check-sources` a week before each blackout | A changed Fed page should fail loudly before it is needed | Command output; a failure gets an issue before any fix |
| Freeze | `python3 scripts/snapshot.py freeze <snapshot>`; each run records the hash it read | Proves which inputs a prediction used (E1) | `FROZEN.json`, each `run.json`, [results/INDEX.md](results/INDEX.md) |
| Published before the decision | Commits pushed before 2 p.m. ET on decision day; checked against GitHub's push events | A prediction made after the fact is worthless (E2, AC8) | e9d32a9 pushed Dec 8 3:39 p.m. ET; plain baseline 765c691 8:59 p.m. ET |
| Profile wording (D54, #32) | `python3 scripts/check_profile_wording.py --run <run-dir>`: flags profile quotations an output presents as if its cited evidence said them | Catches the December Warsh failure mode before the owner's read; it found it in all three December Warsh outputs | `tests/test_check_profile_wording.py`; `tests/e8-retest-32.md` |
| Memorization probe (D5) | `scripts/memorization_probe.py`: a fresh, input-free call asked to recall each backtest outcome | Backtests mean little if the model already knows the answer | `results/memorization-probe/README.md`: no recall of Sep/Oct, exact recall of a Jan 2026 control |

### Layer 3: evaluating the predictions (§6, §6a)

| What | How | Why | Evidence |
| --- | --- | --- | --- |
| Scores against what happened | `scripts/score_committee.py` per run; `pool_runs.py` for the official prediction; `december_report.py` | The outcome comes only from a *later* snapshot, so scoring can't leak into a prediction | Each `run-*/score.md`, `december-report.md` |
| Baselines | Market's most likely outcome and no change (rate); everyone with the majority and last meeting's dissenters (votes); copy the last statement; repeat the last SEP; the plain model (D50) | Principle 3: a result only counts where it beats the simplest alternative | Scored beside every run; ties read as parity (D51); a second plain-model call after the fact gives it a spread (#34) |
| Standards set in advance | E1–E9 with pass rules a stranger can apply, written before the final runs (D43) | Principle 2: the goalposts are fixed before the kick | §6a; commit 34f28df |
| Repeat runs (D4, D34, D35) | 3 final December runs, pooled; every run kept | Model output varies; one run could be luck | `pooled-d35.md` gives the split (36 of 36 for +25) |
| Model grader for reasoning (E8, D44) | Fresh grader subagents on a different model see only what each member saw; planted mismatches must be caught or the batch isn't trusted; every attempt kept | Checks judgment (does the view follow from the cited evidence?) at a scale a person can't | `results/*/reasoning-grades/`; #17, #24 (D49 design change, disclosed) |
| Person checks | Owner reads 3 members per final run (E8, decides it); agreement with the model grader measured; AC4 judgment; hand check of the copy-last baseline (AC7) | Only a person can judge some things, and the model grader has to be calibrated against one | `tests/reasoning-grader-calibration.md` (agree on 7 of 9), `tests/member-pilot.md`, `tests/copy-last-hand-check.md` |
| Retest after a fix (#32) | The failing member rerun on the same frozen inputs with only the fix changed, 3 calls, checked by code and read by the owner against the same E8 standard; labeled after the fact | A fix only counts if a fresh run against the same criterion shows it | `tests/e8-retest-32.md`, `results/2026-12-09-final/retest-32-warsh/` |
| Can a reader understand it? (E9, AC9) | Fresh-reader checks, then a timed peer trial: a reader who doesn't follow the Fed, unaided, 5 minutes | The page is useless if its answer can't be read | `tests/readability-check.md`, `readability-check-2.md`, `tests/peer-trial.md` (met on trial 3; trials 1–2 kept) |
| The verdict | Written against E1–E9 and the weighing rule, from the scores only (D48), with its limits | Turns many scores into one honest judgment, including what wasn't tested | `docs/WRITEUP.md#december-9-2026` |

### When a check fails

A failure gets an issue (or an issue comment) **before** the fix, the failed attempt is kept, and the fix is re-checked the same way
(for example #24 the model grader, #26 the truncated plain-baseline call, #14 the "12-0" vote parse, #29 the page's bottom bar). A
check is never loosened to make a result pass; a change to a scoring file needs a recorded decision and a new lock (#18).

## 8. Boundaries

- Public sources only, each linked. No personal information about anyone beyond their public
  role and public statements.
- Simulated text is never presented as something a real participant said.
- Collection scripts read from public sites only; they don't log in, and they respect the
  sites' rate limits. Any needed API key is mine, kept in an environment variable, never committed.
- Frozen snapshots and committed December outputs are never edited after the fact.
- No API automation or spending without a decision recorded here first.
- **A failure gets an issue before its fix** (from 2026-11-29; #14 comment): if a collector, check,
  run or the scorer fails, open an issue with the failing command and its output first; the fixing
  commit references it, and the issue records the result before and after, each with its commit. A
  broken run is kept and a new run added.
- **The scorer is locked** (#18): the scoring files and their tests match `tests/scorer-lock.json`
  (taken at the D43 commit); changing one needs a recorded decision and a new lock entry, with the
  old one kept.

## 9. Decisions

| # | Decision | Recorded |
| --- | --- | --- |
| D1 | Member skills hold reasoning; dated evidence comes from the snapshot. Limitation: profiles written with November knowledge (§4) | 2026-11-12 |
| D2 | Market pricing recorded by hand from Bloomberg WIRP the day before each meeting; fallback dated news articles citing FedWatch; source recorded per number (§4) | 2026-11-12 |
| D3 | Statement: primary = same sentences changed; secondary = word similarity vs. copy-last baseline (§6) | 2026-11-12 |
| D4 | 3 runs per backtest meeting; December: 3 early, 5 final (§5). *Counts superseded by D26, then D34.* | 2026-11-12 |
| D5 | December is the headline; backtests reported separately as supporting evidence, flagged for memorization (§6) | 2026-11-12 |
| D6 | Two December runs: data frozen November 28 (early) and December 7 (final) (§4) | 2026-11-12 |
| D7 | Speeches: 6 months before each cutoff, 10 most recent per member, plus all dissent statements (§4) | 2026-11-12 |
| D8 | Economic data series list (§4) | 2026-11-12 |
| D9 | Member skills built in two batches of 5 after the pilot; batch 1 reviewed before batch 2 | 2026-11-12 |
| D10 | Pilot members: the two 2026 voters who diverged most (by dissents and speeches), proposed by the agent and confirmed by me | 2026-11-12 |
| D11 | A first draft of the final artifact is built from September results so December results can be added on December 9 | 2026-11-12 |
| D12 | Members' own words stop at the blackout; official records and economic data follow the data cutoff (§4) | 2026-11-12 |
| D13 | A bare date counts as 11:59:59 p.m. ET that day (§4) | 2026-11-12 |
| D14 | Reusability: meeting as input everywhere, roster per meeting, versioned profiles, README run steps (§3) | 2026-11-12 |
| D15 | A December rehearsal run on a snapshot frozen as of the rehearsal day, after #2–#4; labeled rehearsal, never a prediction (AC12) | 2026-11-12 |
| D16 | Every dissent has a **type** — *rate* (wanted a different rate decision) or *guidance* (accepted the rate, objected to the statement's guidance or bias) — and a **lean** (hawkish/dovish). April 2026's Hammack, Kashkari, and Logan are guidance / hawkish. Unclear cases are flagged for me, not guessed. The scorer treats rate and guidance dissents separately (§6) | 2026-11-12 |
| D17 | Verification is automated: every collector ends by running `scripts/verify_snapshot.py`, which re-derives each fact by an independent route (vote counts vs. dissenters and roster; roster of 12 with a Chair; SEP dot counts vs. the page's stated participant count and recomputed medians vs. Table 1; each statement vs. a second extraction of the Fed's page; cutoffs). My manual job is skimming `tests/verification-report.md`. I still approve issues, decisions, and freezes | 2026-11-12 |
| D18 | **Video-only items** are excluded from member evidence and logged as excluded with the reason; the slot goes to the next eligible text item | 2026-11-12 |
| D19 | **Thin evidence:** the Chair's press-conference transcripts are added (same cutoffs; attributed to whoever was Chair at that press conference; not counted toward the 10). **Evidence floor:** a member with fewer than 4 eligible items in the 6-month window gets a 12-month window, logged | 2026-11-12 |
| D20 | **Relevance:** items about monetary policy, inflation, or the economy rank ahead of other topics (e.g. bank supervision), then most recent first, still capped at 10. What was skipped and why is logged. Items whose topic is unclear are flagged for me, not guessed | 2026-11-12 |
| D21 | **Off-topic fill:** before filling a member's cap with non-economy items, reach back up to 12 months for economy items. Non-economy items (other or unclear) fill **at most 2** of the 10 slots. Applies to every member | 2026-11-12 |
| D22 | **Kashkari:** search minneapolisfed.org for his written essays, op-eds, or articles (not video) in the window. If none, his evidence is his two dissent statements; he is labeled **thin evidence** (`data/member-notes.json`, read by his profile in #5) and is a planned hard case in the pilot | 2026-11-12 |
| D23 | **Topic calls:** the agent proposes economy or other, with a one-line reason from the text, for each item in `data/topic-calls.json`; the owner approves the list before any call is applied | 2026-11-12 |
| D24 | **Classifier:** "AI" is not an off-topic signal. An item that discusses labor markets, productivity, wages, or inflation (5+ mentions) counts as economy regardless of its other topics. The 15 D23 topic calls were approved as proposed and applied. Powell is labeled thin evidence (same treatment as Kashkari, D22): 1 economy item in the October and December windows | 2026-11-12 |
| D25 | **Cost:** per snapshot, build once (mechanically, `scripts/build_digests.py`) a shared economic briefing and a per-member evidence digest of verbatim quotes with item ids; member runs read one run packet (skill + briefing + digest) instead of full items and still cite snapshot item ids. Target about 25k tokens per member run. A check confirms every digest quote appears word for word in its cited item. Both the full-item and digest pilot results are kept | 2026-11-12 |
| D26 | **Repeat runs** reduced: 2 per backtest meeting, 3 for the early December run, 3 for the final December run (supersedes D4's counts) | 2026-11-12 |
| D27 | **Digest selection fix:** stance and conclusion sentences rank first; both halves of every conditional are kept; the conclusions of the Chair's speeches and press conferences and the latest minutes' policy discussion are always included; a check confirms each member's strongest stance sentences from the full text appear in their digest. Member runs write their own output files (no transcribing). Digest pilot rerun as digest-run-2 | 2026-11-13 |
| D28 | **Market expectations and acceptance test:** the briefing gets a "Market expectations for this meeting" section: pricing sentences from the minutes and other pre-cutoff Fed records, always included and covered by the coverage check. Member acceptance tests score each member's vote **on the actual Chair proposal**; the member's own standalone guess of the proposal is recorded but not pass/fail. Predicting the proposal is tested in #9 (Chair skill and runner) | 2026-11-14 |
| D29 | **Committee-run cost design (applied in #9; member template ready now):** each member is called once and returns its economy view, preferred policy, and an explicit **voting rule** (which proposals it supports and which it would dissent against, and why). The Chair skill then proposes. Votes are derived from each member's rule without a second call; only members whose rule doesn't clearly cover the actual proposal get a second call, and those are logged. After the first full September committee run, total tokens are reported so the owner can confirm the D26 run counts fit the seat | 2026-11-14 |
| D30 | **Dissent likelihood:** every member output gives a dissent probability (0–100%) for each candidate proposal alongside the yes/no/unclear rule, the same for all members, consistent with the rule. The scorer reports a Brier score for dissent predictions so close calls are distinguishable from confident misses. Applies to batch 2 and all committee runs; batch 1 is not rerun | 2026-11-14 |
| D31 | **Dissent baselines** reported next to every member and committee result: (1) everyone votes with the majority; (2) last meeting's dissenters dissent again. Compared on vote accuracy and Brier score, with baselines given the historical dissent base rates (from the snapshot's own vote records) as their probabilities. If the model doesn't beat a baseline, that is reported as is; scoring criteria are not changed to look better | 2026-11-14 |
| D32 | **Chair proposal (for #9):** the Chair skill does not propose its own preferred policy. After the first round it reads every member's preferred policy, voting rule, and dissent likelihoods, plus market expectations and the latest minutes, and proposes the option with the broadest support, using its own view only to break close calls. Its output states the expected vote count and expected dissenters. Tested on September and October with the stored batch 1/2 member outputs as the first round; scored against the actual decision | 2026-11-14 |
| D33 | **Chair rule (primary; supersedes D32):** the Chair proposes the policy preferred by a majority of voters' first-round preferred policies (if no option has an absolute majority, the most-preferred option); on a tie, the Chair's own preference decides. The Chair still reports the expected vote count and dissenters. D32 ("broadest support") is kept as a secondary comparison rule: every committee run computes the proposal under both rules from the same first-round outputs and reports both; **D33's is the official prediction**. **D33 was chosen after seeing October** (where D32 proposed +25 and the actual decision was a hold), so October is in-sample for the Chair rule; **December is the clean test.** Committed 2026-11-14, before any December data | 2026-11-14 |
| D34 | **Run counts (cost; supersedes D26):** backtests use the stored batch member outputs as run 1, plus one fresh full committee run each for September and October; December gets 2 early runs and 3 final runs. Note: batch 1 stored outputs lack D30 dissent likelihoods (derived from the voting rule where needed) | 2026-11-14 |
| D35 | **Pooled official prediction across repeat runs (pre-registered 2026-11-15, before any December data):** the September fresh run showed the official D33 call can be a 6–6 coin flip in a single run. For any snapshot with repeated runs, the official prediction pools all runs' first-round preferred policies (e.g., 3 runs × 12 members = 36): the official decision is the pooled majority, the Chair's preference breaks exact ties, and predicted dissenters are members whose mean dissent likelihood across runs (on the official decision) is above 50%. The pooled split is reported so close calls are visible. Per-run D33 and D32 results are still reported. **Fallback:** if usage limits prevent 3 final December runs, 2 final runs are acceptable and pooled the same way. *Implementation (`scripts/pool_runs.py`):* as in D33, with no absolute majority the most-preferred option wins; the Chair's preference is the Chair's most frequent first-round preference across the pooled runs; if the Chair's own runs split evenly on the tied options, D36 applies; batch 1 stored outputs use D30 likelihoods derived from the voting rule (yes 10, unclear 50, no 90) | 2026-11-15 |
| D36 | **Split-Chair tie in a D35 pooled vote (pre-registered 2026-11-15, before any December data):** if a D35 pooled vote is an exact tie and the Chair's own runs also split evenly, the official decision is the outcome with the higher market-implied probability in `data/market-pricing.csv` as of the snapshot's data cutoff (the latest row with an as-of date on or before the last day the snapshot's data may cover). If no market pricing row exists, the official decision is no change. Replaces the "unresolved" case in D35. If the pricing gives the tied outcomes equal probability, the official decision is also no change (owner confirmed 2026-11-15) | 2026-11-15 |
| D37 | **#13 rehearsal scope (cost):** stage 2 (the full rehearsal committee run) is skipped: the September and October fresh runs already exercised the full pipeline end to end, and the tokens are reserved for December. Stage 1 is kept: build a December snapshot as of the rehearsal day with the README commands, validate, freeze and verify it, assemble a dry run from stored outputs with no model calls (labeled rehearsal; the scorer refuses it), log each step's timing and problems in `tests/rehearsal-<YYYYMMDD>.md`, then delete the test snapshot | 2026-11-15 |
| D38 | **Dots label (display only; no numbers change):** the partial-dots label states the actual number of participants who submitted projections for that SEP (18 in September 2026), read from the snapshot's SEP (its "... participants submitted" sentence, else the largest per-horizon dot count), not a fixed 19. Applied in the scorer, the page data builder and the headline report; new run outputs no longer state a participant count, since it isn't known until the SEP is released. Stored run outputs are not edited | 2026-11-15 |
| D39 | **Simulated vs. actual labels (display only; no numbers change):** every example on the page says whether it is simulated or actual. In the executive summary flow, model outputs are prefixed "Simulated:" and agents are called "the simulated [Name]"; wherever an actual outcome exists it is shown next to the simulated one (e.g. Vote: "Simulated: 10–2, the simulated Hammack and the simulated Logan dissent. Actual: 10–2, Hammack and Cook dissent."). The same rule applies to the key-finding line and the member rows and cards elsewhere on the page. A test fails if a summary example names a member next to a vote, dissent or quote without a "Simulated" or "Actual" label | 2026-11-15 |
| D40 | **Interactive explainer (display only; no numbers change, no new model runs):** the page gets a full-screen walkthrough of one real meeting, opened from the executive summary and closed with "Back to summary": inputs locked into a snapshot, the committee table, the Chair's tally (D33 with D32 faded), the vote with the actual vote beside it, the statement redline with the Fed's actual edits, and a scorecard against baselines. A meeting switcher lists every meeting with runs (December appears once its runs exist). Every model output is labeled Simulated and every real outcome Actual (D39); the simulation banner stays visible; reduced motion gives instant transitions; keyboard and 375px phone width supported; no libraries or network calls; all content from `data.js` | 2026-11-15 |
| D41 | **One linear walkthrough (display only; no numbers change, no new committee runs):** the #10 page becomes a single walkthrough that replaces the separate executive summary and explainer and reuses their pieces: intro (defaults to the meeting with real dissents; switcher for the others; December appears once runs exist) → the question and market expectations → inputs → committee → the Chair's proposal → vote → statement → how it scored → overview (what it is, one-diagram how it works, what's built, results at a glance with December first, key finding) with an "Explore further" section collapsed by default. Each step: one idea, a plain-language takeaway headline generated from the data, the visual, a one-line "what you're looking at" caption; tap-to-define terms; one legend (dove-to-hawk; Simulated vs Actual); "Step n of 8", Next/Back, arrow keys, "Skip to overview"; nothing animates unless the reader clicks Next. D39 labels, pinned banner, data-only, reduced motion, 375px, keyboard, no libraries or network calls all still apply. A fresh-reader readability check is kept in `tests/readability-check.md` | 2026-11-16 |
| D42 | **Dot plot at every meeting (display only; no numbers or scoring change, no new model runs):** the walkthrough's scoring step and the overview show the same dot plot chart for every meeting in place of a "no dot plot" message. One panel per horizon (the meeting's year, the next two years, the longer run): simulated voters' dots next to the Fed's dots, both medians marked. At an SEP meeting the Fed side is that meeting's plot, labeled "Simulated (n voters)" and "Actual (n participants)" (counts from data, D38). At a meeting without an SEP (or before its SEP is out) the Fed side is the most recent official plot from before the meeting, labeled "Most recent official dot plot (date); the Fed doesn't publish one at this meeting.", drawn hollow, with a "Not scored" caption. Tapping (or Enter on) a simulated dot shows which simulated member it belongs to and rings that member's dots in every panel; the Fed's dots are anonymous and never labeled. The dot plot glossary tooltip says what a dot plot is and that the Fed publishes one four times a year. Simulated members submit dots only at SEP meetings (run template), so the October run has none; its chart says so rather than borrowing another run's dots. D39 labels, data-only, reduced motion, 375px, keyboard, no libraries or network calls still apply | 2026-11-16 |
| D43 | **Evaluation criteria and standards (#15), approved by the owner 2026-11-29 ("Approve D43"):** §6a answers the seven evaluation questions and sets nine criteria with sources, graders, baselines and pass/fail standards (E1–E2 integrity gates; E3 rate; E4 dissents and votes; E5 statement; E6 dots; E7 cost and timing; E8 grounded reasoning; E9 reader understanding) and how they are weighed. Written after the early December runs and before the final runs and the decision; September and October rows are labeled after the fact. Scorer and metrics unchanged | 2026-11-29 |
| D44 | **Model grader for E8 (#17), approved by the owner 2026-11-29 ("Approve D44 and D45"):** E8's grader becomes code + model + person; the pass standard is unchanged. Fresh-context grader subagents on a different model (Sonnet; members are Opus) grade each member's economy view and preferred policy against only the evidence lines tagged with the ids it cites, from that member's own packet; two planted mismatches per batch (claim from one member, evidence from another; key kept out of the packet) must be marked unsupported or the batch is not trusted. Every grading attempt is kept. Calibrated against the owner's E8 marks (`tests/reasoning-grader-calibration.md`, members chosen by a seeded draw). Cost about 190k tokens per run | 2026-11-29 |
| D45 | **Data and AI notice on the page (#20; display only, no numbers change), approved by the owner 2026-11-29 ("Approve D44 and D45"):** the opening step shows a short notice from the page data (`NOTICE` in `build_artifact_data.py`): Simulated content is AI-written and never said by a Fed official; inputs are public and frozen in dated snapshots; prompts are processed by Anthropic; the page collects and stores nothing; not investment advice. The README keeps the full data notice | 2026-11-29 |
| D46 | **The page represents the whole project (#22; display only, no numbers or scoring change, no model runs), requested by the owner 2026-11-29 ("ok i want you to do everything now and make sure the artifact is representative of the entire thing."):** the overview adds "December: the live test" (the early prediction in plain words, the market odds beside it with the parity caveat when the market had 90%+ on it, and the timeline with each step's status) and "How it's judged" (E1–E9 with each one's current status: met, on track so far, pending, not met); Explore further adds "How the results are kept honest", "Decisions that shaped it" and "Credits and AI use". Every status is computed from the repo (freeze hashes, the commits that added each run and whether they are pushed, tokens, citations, grader results, the owner sheets); all text comes from `build_artifact_data.py` (`project`). The December card uses plain words instead of option keys | 2026-11-29 |
| D47 | **Page at a high level, readable by a non-expert (#23; display only, no numbers or scoring change, no model runs), requested by the owner 2026-11-30 ("update the artifact to ensure that it reflects the entire project and makes sure its as high of a level it can be while maintaining literacy"):** a fresh-context reviewer read every screen's text as a newcomer and as a grader; its 25 findings and what was done about each are in `tests/readability-check-2.md`. Main changes: the opening screen gives the answer so far; past meetings are labeled as re-runs (not clean tests) and December as early vs official; the unscored December screen shows what will be compared with which baseline; internal codes are removed from page text; "What testing caught" and "Limits in brief" join the overview; the Logan/Cook wording is corrected. All text comes from `build_artifact_data.py` | 2026-11-30 |
| D48 | **Who writes the verdict, decided by the owner 2026-11-30 ("im gonna have you write the verdict yourself"):** after Dec 9 the agent writes the verdict against E1–E9 and the weighing rule (§6a), from `december_report.py` and the scores only, and labels it as agent-written in the write-up and the AI use note. It changes no standard or score. The owner still does the person checks that only a person can (E8 reads, E9 peer trial) | 2026-11-30 |
| D49 | **Planted grader cases carry only the other member's own speeches (#24), approved by the owner 2026-12-08 ("Approve D49"):** in `grade_reasoning.py` a planted mismatch now keeps only the evidence member's `speech:` items; shared `econ:`/`fed:` items are dropped, because they can genuinely support part of any member's claim (final run 1 missed the same planted case twice: Powell's claim with Waller's evidence, graded "partly"). Pass standard unchanged. All three final runs are re-graded with the fixed grader; every earlier attempt is kept and the before/after is recorded in #24. Made after seeing the failure; trade-off: planted cases without data lines may be easier to spot, so passing is easier | 2026-12-08 |
| D50 | **Plain-model baseline every meeting (#26), approved by the owner 2026-12-08 ("approve both but i dont want this to just be for january but all in the future"):** the same model, the same inputs (briefing plus every voter's digest), one call, no member skills, Chair rule or second calls; committed before each decision and scored on E3–E5 beside the committee (§6a). Standards unchanged; dots not covered | 2026-12-08 |
| D51 | **Ties with a baseline read as parity, not added value (#27), same approval:** for E4 member votes and E6 dots, a pass resting only on equality is reported as parity in the verdict and on the page; pass marks unchanged; every meeting from December 2026 on (§6a) | 2026-12-08 |
| D53 | **Stricter member-votes standard from January 2027 (#33), approved by the owner 2026-12-10 ("I would support adopting the stricter voting rule starting in January. Requiring a proposal to receive more votes than the baseline ensures that approval reflects actual support rather than simply a tie. I also think it makes sense to apply this prospectively so that December decisions remain unaffected."):** for every meeting from January 2027 on, the member-votes part of E4 passes only if the committee's member votes on the actual proposal are **more than** the best baseline's; a tie fails (it was "≥ the best baseline" under D43). Prospective only: December 2026 and the backtests keep the D43 standard as written and their reported results are unchanged. The scorer is unchanged (it reports the counts; the pass rule is applied in the verdict and on the page). Proposed after a rubric preview flagged the tie-passing standard. (D52 is reserved for the proposal in #25.) | 2026-12-10 |
| D54 | **Members say where a view comes from; a profile-wording check (#32), approved by the owner 2026-12-10 ("Do everything that you think will increase my points"):** member rule 7 (all 12 skills): wording or a test taken from the profile must cite an evidence line that says it, or be labeled as coming from the profile. `scripts/check_profile_wording.py` (outside the scorer lock) flags 5-word runs an output shares with a profile quotation but not with its packet evidence. Cause found Dec 10: the December Warsh test was real Warsh wording quoted in his profile but absent from his citable evidence (the earlier "background knowledge" explanation was wrong). Retested after the fact on the frozen December inputs, Warsh only, 3 calls (`tests/e8-retest-32.md`): unlabeled profile wording 2/2/3 before, 0/0/0 after; owner's E8 marks no/no before, yes/yes/yes after ("1 yes, 2 yes, 3 yes: small stretch on long yields."); decision unchanged. Applies from the next meeting; December's E8 result (not met) stands | 2026-12-10 |
| Scope | Backtest September and October 2026 first; other meetings are stretch goals (§2) | 2026-11-12 |

## 10. Known limitations

- **Logan's dissent threshold (batch 1, October 2026).** Her profile predicts a hawkish dissent whenever policy is less restrictive than she wants; in October 2026 she supported the hold after the September hike despite saying on Oct 1 she wanted "an additional 50 basis points or more". Her profile is **deliberately unchanged**: revising it after seeing October would fit the model to the answer and void the October test. December is the clean test.
- **Hindsight in profiles (D1):** profiles are written with November 2026 knowledge, though built only from evidence dated before the earliest backtest cutoff and checked for that.
- **Non-dissenters' preferences are unobservable**; they are scored against the decision.
- **Partial dot plot:** the simulation has 12 voters' dots versus about 18 actual participants, so its dots median is partial (September 2026: 3.875 from the 12 voters' stored outputs vs. 4.1 actual).
- **January 2027 voter rotation not built (deferred, #25):** four rotating seats change in January, after the course ends. The voter check and new-member deep dive in #25 are proposed (D52 reserved) but not approved or built; until then new voters are added by hand (`docs/NEW-MEMBER.md`). Deferred by the owner 2026-12-10 ("Yes, mark it deferred"); the issue stays open.
