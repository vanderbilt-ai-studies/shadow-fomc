# Shadow FOMC

*AI 1010 final project (solo) · **Status (2026-11-29): backtests scored; December early prediction
committed and its reasoning graded; December final runs Dec 7–8; scoring Dec 9.** All 204 tests pass at
the latest commit (`python3 -m unittest discover -s tests`). Every run records the commit it ran against in its `run.json`.*

A simulation of the Federal Reserve's rate committee (FOMC). Each of the 12 voting members is an
AI agent built from that person's public record. Given only information published before each
meeting's cutoffs, the committee predicts the decision, each vote and any dissent, the edits to the
statement, and the dot plot, shows its reasoning with sources, and is scored against what happened
and against simple baselines. **Every output is a simulation, not statements by Federal Reserve
officials.**

**Read first:** [SPEC.md](SPEC.md) (the working specification; §6a evaluation and standards; §9 all
decisions D1–D48) · [docs/WRITEUP.md](docs/WRITEUP.md) (what testing changed, results, limits) ·
[issues](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues) (#1–#23, each with goal, criteria, boundary and stop rule) ·
[docs/HANDOFF.md](docs/HANDOFF.md) (current state).

## The decisions that mattered most

1. **Replaced the Chair rule after it failed October (D32 → D33), and kept December as the clean
   test.** The first rule proposed whatever the fewest members would vote against; it proposed a
   hike in October when the committee held. D33 takes the majority of preferred policies. Because it
   was chosen after seeing October, October is in-sample for it. Records: [SPEC §9 D33](SPEC.md#9-decisions),
   [0513475](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/0513475), [October score](results/2026-10-28/run-1/score.md).
2. **Rebuilt the evidence digests when cheap packets dropped the decisive sentences (D25 → D27).**
   Both September runs expected a hold under D25; D27 ranks stance and conclusion sentences first.
   Records: [pilot results](tests/member-pilot.md#digest-version-after-the-d27-fix-digest-run-2), [3ea343c](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/3ea343c).
3. **Refused to refit profiles to October's surprises.** Logan signaled tightening and didn't
   dissent; Cook did. Editing their profiles after seeing October would void the test, so both
   stay as written and the miss is a stated limit. Records: [SPEC §10](SPEC.md#10-known-limitations),
   [write-up](docs/WRITEUP.md#what-testing-changed).
4. **Pre-registered how repeat runs become one prediction (D35, D36) before any December data.**
   Records: [SPEC §9 D35–D36](SPEC.md#9-decisions), [1ff6b9b](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/1ff6b9b),
   [early pooled prediction](results/2026-12-09-early/pooled-d35.md).
5. **Spent the token budget on real runs, not a rehearsal (D37).** The September and October fresh
   runs already exercised the full pipeline, so the rehearsal's committee stage was skipped and
   recorded as skipped. Records: [SPEC §9 D37](SPEC.md#9-decisions), [rehearsal stage 1](tests/rehearsal-20261115.md),
   [b514d85](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/b514d85).

## What exists and how to try it

- **The page:** an interactive walkthrough of one meeting with the simulated committee beside the
  real outcome ([live page](https://claude.ai/artifact/6pGgoyBAJPrrF8LEWszHPa?sk=TfpZo6mZU2HiwoUFan_WeA), open to the Vanderbilt Claude organization; [recorded walkthrough](docs/DEMO.md) of every screen; source [artifact/index.html](artifact/index.html)). To run it locally: `python3 scripts/build_artifact_data.py`, then
  `python3 -m http.server 8765 --directory artifact` and open http://127.0.0.1:8765/ (opening the
  file directly doesn't load `data.js`).
- **The results:** each run is in `results/<meeting>/run-<n>/` with its inputs (`snapshot-hash.txt`,
  the frozen snapshot), the commit it ran against and its token use (`run.json`, `tokens.json`),
  the raw member outputs (`members/*/out/`), and its score (`score.md`).
- **Run a meeting:** the steps are in [Run the next meeting](#run-the-next-meeting) below and in
  `.claude/skills/meeting-runner/SKILL.md`; tests: `python3 -m unittest discover -s tests`.

## See it working

**[Open the live page](https://claude.ai/artifact/6pGgoyBAJPrrF8LEWszHPa?sk=TfpZo6mZU2HiwoUFan_WeA)** (anyone signed in to the Vanderbilt Claude organization), or read the
**[recorded walkthrough](docs/DEMO.md)** of every screen. The screenshots below walk through the October 28 meeting
(the one where members really dissented) as a phone reader sees it, in order. All are in
[tests/artifact-screenshots/walkthrough/](tests/artifact-screenshots/walkthrough/).

<table>
<tr>
<td width="33%"><img src="tests/artifact-screenshots/walkthrough/d45-notice-375.jpg" alt="Opening step: meeting choice and the data and AI notice"><br><b>1. Opening.</b> Pick a meeting; the data and AI notice is on this first screen.</td>
<td width="33%"><img src="tests/artifact-screenshots/walkthrough/p3-committee.jpg" alt="The simulated committee, one seat per voter"><br><b>2. Committee.</b> Each simulated voter's preferred policy, with its cited sources.</td>
<td width="33%"><img src="tests/artifact-screenshots/walkthrough/p4-proposal.jpg" alt="The Chair's proposal from the majority of preferences"><br><b>3. Proposal.</b> The Chair's rule (D33) turns preferences into one proposal.</td>
</tr>
<tr>
<td><img src="tests/artifact-screenshots/walkthrough/p5-vote.jpg" alt="Simulated vote next to the actual vote"><br><b>4. Vote.</b> Simulated vote beside the actual one: Hammack's dissent caught, Cook's missed.</td>
<td><img src="tests/artifact-screenshots/walkthrough/p6-statement.jpg" alt="Statement redline against the Fed's actual edits"><br><b>5. Statement.</b> The simulated edits as a redline, next to the Fed's actual edits.</td>
<td><img src="tests/artifact-screenshots/walkthrough/d42-4-october-phone.jpg" alt="Scorecard and dot plot"><br><b>6. Score.</b> Every output against reality and the simple baselines, with the dot plot.</td>
</tr>
</table>

Desktop views: [scored October meeting](tests/artifact-screenshots/walkthrough/d42-2-october-desktop.jpg),
[September dot plot](tests/artifact-screenshots/walkthrough/d42-1-september-desktop.jpg),
[overview](tests/artifact-screenshots/walkthrough/p8-overview.jpg), [December live test](tests/artifact-screenshots/walkthrough/d46-1-december-desktop.jpg), [how it is judged](tests/artifact-screenshots/walkthrough/d46-2-judged-phone.jpg), [how results are kept honest](tests/artifact-screenshots/walkthrough/d46-3-honest-phone.jpg), [opening answer](tests/artifact-screenshots/walkthrough/d47-1-opening-answer.jpg), [December committee](tests/artifact-screenshots/walkthrough/d47-2-december-committee.jpg), [what testing caught](tests/artifact-screenshots/walkthrough/d47-4-testing-caught-phone.jpg). A December result screenshot is added
after the decision (#19).

## How the results are kept honest

- **No hindsight in the inputs:** every snapshot is frozen with a hash before its runs; each run
  records the hash it read (E1).
- **The scorer can't drift:** the scoring files are fingerprinted at the commit where the
  evaluation standards were approved; `tests/test_scorer_lock.py` fails if any changes, and the
  December report prints the lock status (`python3 scripts/scorer_lock.py check`, #18).
- **Three kinds of grader:** code for exact checks (citations resolve, votes, statement diff),
  a model grader for judgment (does each member's view follow from the evidence it cites?, #17)
  and a person where only a person can judge (my E8 reads, the peer trial). The model grader is a
  different model from the members, sees only what each member saw, and is tested with planted
  mismatches it must catch; its agreement with my own reads is recorded in
  [tests/reasoning-grader-calibration.md](tests/reasoning-grader-calibration.md).

## Findings so far

- **Rate decision:** right at both backtest meetings, but so was market pricing (90.7% and 83% on
  the actual outcome), so no added value over the market is shown ([write-up](docs/WRITEUP.md#backtest-results)).
- **Dissents and votes:** the model ties the best simple baseline on member votes and edges it on
  Brier score at both meetings, by a small margin; in October it named Hammack but also a false
  dissent (Logan) and missed Cook.
- **Statement:** closer to the Fed's real edits than copying the last statement at both meetings.
- **Dots:** September's 12-voter median was slightly *worse* on average than repeating the last
  projections (0.356 vs 0.350 points), a partial comparison (12 voters vs 18 participants).
- **December (the clean test):** early prediction committed Nov 29: a 1/4-point hike, 12–0, no
  dissents. Final prediction and score pending; judged against the standards in [SPEC §6a](SPEC.md#6a-evaluation-d43-15).

**Limits:** two backtest meetings is a small sample; profiles were written in November with
hindsight; non-dissenters' preferences can't be observed; market numbers come from news reports of
FedWatch, some stale ([SPEC §10](SPEC.md#10-known-limitations)).

## Data notice

Shadow FOMC collects only public information and stores nothing about the people who use it. The
page has no forms and keeps nothing in the browser.

- **Anthropic (Claude Code, Claude Opus 5.5):** every prompt, evidence packet, and repository file
  an agent reads is sent to Anthropic for processing under my course Teams seat. I don't know the
  exact retention terms that apply to that seat beyond Anthropic's published policies.
- **St. Louis Fed FRED/ALFRED API** (`api.stlouisfed.org`): the collector sends series IDs, dates,
  and my API key (kept in `FRED_API_KEY` or an untracked `.env`, never committed).
- **Federal Reserve sites** (federalreserve.gov and the New York, Philadelphia, Cleveland,
  Minneapolis, and Dallas Fed sites): the collectors request public pages; they send nothing else.
- **News sites** with FedWatch figures were read by an agent's web fetch (through Anthropic); the
  numbers were entered by hand with their URLs.
- **GitHub** hosts this repository; **claude.ai** hosts the private copy of the page.
- **Google Fonts:** viewing the page makes your browser request fonts from Google, which receives
  your IP address and browser details.

## Credits

Public records and speeches: the Board of Governors of the Federal Reserve System and the Federal
Reserve Banks of New York, Philadelphia, Cleveland, Minneapolis, and Dallas. Economic data:
FRED® and ALFRED®, Federal Reserve Bank of St. Louis (this product uses the FRED® API but is not
endorsed or certified by the Federal Reserve Bank of St. Louis). Market probabilities: CME Group's
FedWatch tool as reported by 247 Wall St, Norada Real Estate, and StockTwits (via Yahoo Finance),
each linked in `data/market-pricing.csv`. Fonts: IBM Plex Mono and Public Sans (SIL Open Font
License). PDF text extraction uses Apple's PDFKit.

## AI use

- **Tools and model:** Claude Code (desktop app) with Claude Opus 5.5 for all development (every
  commit is co-authored), for the simulated members and statement writer (one subagent per call,
  each reading only its own packet), and for web research (Fed pages, market reports).
- **What I asked it to do:** draft and implement the issues, write the collection scripts,
  checks, scorer and page, run the committee, and draft documentation including this README.
- **Verdict:** at my request (D48), the agent writes the December verdict against the standards from the
  scores alone, labeled as agent-written; I do the checks only a person can (the E8 reads, the peer trial).
- **What I kept, changed, or rejected:** I approved every issue, decision, freeze, and committee
  run; I corrected the agent's choices where the evidence said so (the five decisions above, the
  topic calls in `data/topic-calls.json`, the hand checks in `tests/spot-checks.md`, and the AC4
  judgment in `tests/member-pilot.md`), and rejected refitting profiles after October.
- **Validation:** the agent's work counts only where a test or result shows it: `tests/` (unit tests,
  `verification-report.md`, hand checks) and `results/` (scored runs against baselines).

---

# Original proposal (Nov 12; kept as written, so its status and timeline are out of date)

## The ambition

Market pricing tells you what the Fed will probably do to the rate. It doesn't tell you
*who* will dissent, *how* the statement's wording will change, or *where* the dots will land —
and it never shows its reasoning. I want to build a transparent, reasoned prediction of
each FOMC meeting that anyone following Fed policy (students, analysts, people recruiting
for finance) can read and check.

The stretch is doing this as a committee rather than a single forecast: 19 distinct
participants, each grounded in their own speeches, testimony, and dissent history, running
the meeting's actual structure — economy go-round, policy go-round, Chair's proposal, vote,
dissents. The output is not a number but the products the real meeting produces: an edited
statement and a Summary of Economic Projections dot plot. It is meant to be rerun every
meeting, building a public track record.

The real test is the **December 8–9, 2026 meeting**. Fed speeches freeze when the blackout
begins on **November 28**; economic data keeps coming out, so the data freezes the **night of
December 7**, after the early-December jobs report. I will publish the prediction before the
decision is announced on December 9 — a genuinely out-of-sample result nobody can fit after
the fact.

## Why this matters to me

Almost everything in finance moves with Fed policy: deal financing, valuations, and how
markets price risk. Most people follow the Fed only through market pricing and headlines,
which tell you what is expected but not how the committee actually reaches a decision. I want
to understand that process — who pushes which way, why someone dissents, why one word in the
statement changes. Building a model that has to reason through it, and then getting graded
live by the real decision, teaches that in a way reading about it can't.

## The opportunity

Without AI, modeling individual policymakers means hand-reading hundreds of speeches and
building a separate judgment for each person. Language models make it possible to give each
participant an agent that reasons from their own words and positions, and to have those agents
deliberate. They can also do what this task actually requires — edit last meeting's statement
sentence by sentence — rather than only predicting a rate. My contribution is the design of
the meeting, the choice of what goes into each agent, and the judgment about what counts as a
good prediction.

## The approach (approved at the consult)

The simulation is built as a set of Claude skills:

- **Member skills:** one per voting member — **12 to start** — each built from that person's
  public speeches, congressional testimony, press conference remarks, and dissent history
  (federalreserve.gov and the regional bank sites). The **7 non-voting participants** are added
  if time allows.
- **Meeting runner:** runs the meeting's structure — economy go-round, policy go-round, Chair's
  proposal, vote, dissents — and collects each member's dots.
- **Statement writer:** edits the previous statement into a new one, shown as a diff.
- **Scorer:** compares each prediction with the actual outcome and with the baselines below.
- **Inputs, with two cutoffs per meeting:** Fed communication up to the start of that meeting's
  blackout, and economic data up to the night before the meeting. The AI pulls all inputs with
  **saved, rerunnable collection scripts**, writing dated snapshots so each run only sees what
  was knowable at the time. Backtests use the same rule.
- **Human checks:** I spot-check the high-stakes facts — dissent history, prior statements, and
  the data releases a meeting turns on — rather than trusting collected inputs blindly.
- **Tools:** the agents run through Claude Code on my course Teams seat, so there is no
  separate API cost; runs are limited by the seat's usage limits. Running automatically through
  the API, with a spending cap, is a possible later upgrade for rerunning every meeting.
- **Backtest:** run on the 2026 meetings before December, then save results so each future
  meeting adds to the track record.
- **Early demonstration:** one full past meeting run end to end, so I can see whether the
  members differ from each other in sensible ways and whether the statement edits look like
  what the Fed actually does.
- **Final deliverable:** an interactive artifact summarizing the whole project — the simulated
  meeting, the December prediction against the real outcome, backtest results against the
  baselines, and limits.

## The evidence

I'll compare against simple baselines that are hard to beat:

| Output | Baseline | What success looks like |
| --- | --- | --- |
| Rate decision | Market-implied pricing before the meeting | Matches at least as often (usually priced in, so not the main test) |
| Dissents | No dissents / last meeting's dissenters | Correctly names who dissents and in which direction |
| Statement | Copy the last statement unchanged | Changes the sentences the Fed actually changed, closer to the real text |
| Dots | Repeat the last dot plot | Median and spread closer to the actual projections |

**Hard cases:** participants whose views recently shifted (their old speeches point the wrong
way) and newer members with few speeches to learn from.

**Known limit of starting with 12:** the real dot plot has 19 anonymous dots, so a 12-member
plot is only a partial comparison until the non-voters are added. The scorer will report dots
with that caveat.

**Biggest risk — the model may already know what happened.** Backtests on past meetings could
look good because the model remembers the outcome, not because the simulation works. I plan
to check this by asking the model to recall each meeting's outcome with no inputs, comparing
backtest accuracy on meetings before vs. after its training cutoff, and treating the December
prediction as the only fully clean test.

## Responsibility

These agents simulate real public officials. Every output will be labeled as a simulation,
agent text will never be presented as something a participant said, and profiles will use
only public sources with links.

## Questions from the consult — now decided

All four consult questions are settled and recorded in [SPEC.md §9](SPEC.md#9-decisions):
start with the 12 voters (D9, D10); December is the headline and backtests are flagged for
memorization (D5); statement scoring is "same sentences changed" first, word similarity second
(D3); and December gets an early run (data frozen November 28) and a final run (December 7) (D6).

## Time and timeline

About 3.5 weeks after the consult, at roughly 6 hours per week, with less over Thanksgiving.
Work is tracked in [issues #1–#13](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues).

| When | What |
| --- | --- |
| Now | Snapshot format (#1); Fed records, speeches, economic data (#2–#4) |
| Before Thanksgiving | December rehearsal on a snapshot frozen that day (#13); member skills (#5–#7) |
| By November 28 | Fed communication frozen as the blackout begins |
| Thanksgiving week (lighter) | Statement writer, runner, artifact draft (#8–#10); September and October backtests |
| Early December | Market pricing and scorer (#11, #12); early December run (data frozen November 28) |
| Night of December 7 | Economic data frozen (includes early-December jobs report); final run |
| By December 9, before 2 p.m. | Prediction published and committed |
| December 9–11 | Score against the actual decision, statement, and dots; interactive artifact; submit |

## Run the next meeting

Shadow FOMC is meant to be rerun every meeting. Steps marked *(added by #N)* get their exact
command when that issue is done.

1. **Register the meeting.** Check the date and whether it has a dot plot (marked * on the
   [Fed calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)), then:
   `python3 scripts/snapshot.py add-meeting --start YYYY-MM-DD --end YYYY-MM-DD [--sep]`
   (add `--variant early --data-cutoff blackout` for an early run).
2. **Check the cutoffs:** `python3 scripts/snapshot.py cutoffs`
3. **Create the snapshot:** `python3 scripts/snapshot.py init <decision-day>`
4. **Collect Fed records:** `python3 scripts/collect_fed_records.py <snapshot>` — previous
   statement, implementation note, minutes, latest SEP, 12 months of vote records, and the
   roster. It then runs `scripts/verify_snapshot.py` automatically: skim
   `tests/verification-report.md` for anything failed or marked NEEDS YOU. If the previous
   meeting's minutes weren't out yet, rerun with `--refresh` after they are.
5. **Collect speeches and testimony** after the blackout begins:
   `python3 scripts/collect_speeches.py <snapshot> --refresh` — up to 10 items per voter from the 6 months
   before the blackout, plus dissent statements. A new Reserve Bank president needs an entry in
   `data/member-sources.json`. Then skim `tests/verification-report.md`; for any "topic unclear"
   item, set its `call` in `data/topic-calls.json` and rerun. Press-conference transcripts are read
   with macOS PDFKit (`scripts/tools/pdf_text.swift`), so this step needs a Mac.
6. **Refresh member profiles** for any new voter or any member whose views have shifted; bump
   `profile_version` *(added by #5)*.
7. **Collect economic data** on or after the as-of date (the day before the data cutoff):
   `python3 scripts/collect_econ_data.py <snapshot>` — needs your FRED key in `.env` (see
   [data/README.md](data/README.md)). If run earlier, the snapshot is marked provisional.
8. **Record market pricing** by hand in `data/market-pricing.csv` (one row per outcome: meeting,
   as-of date, outcome, probability in percent, source type `WIRP` or `news_article`, source, source
   date, URL for articles; Bloomberg WIRP the day before the meeting, D2). Probabilities only, no
   screenshots or exports. Then check it: `python3 scripts/market_pricing.py validate`
   Record a row as of the snapshot's last data day too: a D35 tie with a split Chair is broken by
   pricing as of the data cutoff (D36). `python3 scripts/market_pricing.py show <decision-day>` prints the latest.
9. **Validate and freeze:** `python3 scripts/snapshot.py validate <snapshot>`, then
   `python3 scripts/snapshot.py freeze <snapshot>`.
10. **Run the meeting** the agreed number of times (D34), following `.claude/skills/meeting-runner/SKILL.md`:
    `scripts/runner.py prepare` → one member call each → `runner.py chair` (computed, D33) → `runner.py second`
    (second calls only for unclear rules, D29) → `runner.py decision` → statement call → `runner.py assemble`.
    With repeated runs, the official prediction pools them (D35):
    `python3 scripts/pool_runs.py <snapshot> results/<snapshot>/run-1/chair/runs.json results/<snapshot>/run-2/chair/runs.json … --md results/<snapshot>/pooled-d35.md --json results/<snapshot>/pooled-d35.json`
11. **Publish before the decision:** commit and push the run outputs before 2 p.m. ET on
    decision day.
12. **After the decision:** once a later snapshot has the meeting's vote record and statement, score each run
    and the pooled result: `python3 scripts/score_committee.py <snapshot> results/<snapshot>/run-<n> --md results/<snapshot>/run-<n>/score.md`
    and rerun `pool_runs.py` (step 10). For a backtest, run the memorization probe (D5): for each meeting,
    `python3 scripts/memorization_probe.py prompt <decision-day> results/memorization-probe/<decision-day>/answer.json`
    gives the prompt for one fresh input-free call; then
    `python3 scripts/memorization_probe.py score <decision-day> results/memorization-probe/<decision-day>/answer.json`
    and `python3 scripts/memorization_probe.py summary results/memorization-probe --md results/memorization-probe/README.md`.
    Headline meetings get the side-by-side report (early and final, kept apart from backtests; every score cell says
    "pending" until the actual outcome is in a snapshot): `python3 scripts/december_report.py <decision-day> --md <out.md>`.
    The scorer's own check (the actual outcome scored as a prediction must be perfect):
    `python3 scripts/score_committee.py self-check <snapshot>`. Rehearsal runs are refused by the scorer.
13. **Update the page:** `python3 scripts/build_artifact_data.py` regenerates `artifact/data.js` from `results/`
    (the page itself never changes). Preview locally with `python3 -m http.server 8765 --directory artifact`
    and open http://localhost:8765. Don't publish it without the owner's OK.
