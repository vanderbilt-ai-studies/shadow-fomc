# Shadow FOMC

A simulation of the Federal Reserve's rate committee (the FOMC). Each of the 12 voting members is an
AI agent built from that person's public record. Before a meeting, using only information published
before set cutoffs, the simulated committee predicts the rate decision, each vote and any dissent, the
statement's wording and the dot plot, with its reasoning and sources. Afterwards it is scored against
what actually happened and against simple guesses (the market's odds, "no change", "everyone votes
with the majority", "copy the last statement"). **Every output is a simulation, not statements by
Federal Reserve officials.**

*AI 1010 final project (solo). **Status, Dec 8, 2026:** the official December prediction is committed
(a 1/4-point raise to 4–4.25%, 12–0, no dissents; [details](results/2026-12-09-final/pooled-d35.md));
it is scored after the Fed's decision on Dec 9. All 216 tests pass: `python3 -m unittest discover -s tests`.*

## Three ways to use it

### 1. Look at it (1 minute)
Open the **[live page](https://claude.ai/artifact/6pGgoyBAJPrrF8LEWszHPa?sk=TfpZo6mZU2HiwoUFan_WeA)**
(needs a sign-in to the Vanderbilt Claude organization). It answers three questions on its first
screen (what it predicts for December, what the Fed decided, whether it beat the simple guesses),
then walks through one meeting step by step. No sign-in? Read the
**[recorded walkthrough](docs/DEMO.md)**, which shows every screen.

### 2. Check the results (10 minutes)
Everything is plain files in this repo. For any meeting, `results/<meeting>/` holds:

| File | What it is |
| --- | --- |
| `pooled-d35.md` | The official prediction when there are several runs, and how each member leaned |
| `run-<n>/transcript.md` | One run, member by member: preferred move, reasons, cited sources |
| `run-<n>/statement.md` | The simulated statement (and `statement.diff`, its edits to the last one) |
| `run-<n>/score.md` | The score against what happened and the simple guesses (after the meeting) |
| `run-<n>/run.json`, `tokens.json` | The exact inputs (frozen data fingerprint, code version) and cost |

The two practice meetings re-run after the fact are `results/2026-09-16/` and `results/2026-10-28/`;
the live test is `results/2026-12-09-final/`. What was learned is in [docs/WRITEUP.md](docs/WRITEUP.md).

### 3. Run it for the next meeting (a few hours, spread over the week before a meeting)
**You need:** access to this repository; a Mac (one step reads PDF transcripts with a Mac tool);
Python 3.9 or newer; a free [FRED API key](https://fred.stlouisfed.org/docs/api/api_key.html) for
economic data; and [Claude Code](https://claude.com/claude-code), which runs the 12 simulated members
(about 900k tokens per committee run; 1–3 runs per meeting).

**Easiest:** open this folder in Claude Code and say **"run the next meeting"**. It follows
[.claude/skills/next-meeting/SKILL.md](.claude/skills/next-meeting/SKILL.md): checks your setup,
tells you which step you're on, runs each step, and stops to ask you before anything that costs a lot
or can't be undone (market odds, freezing the inputs, each committee run, publishing).

**By hand:** two commands tell you everything:

```bash
python3 scripts/next_meeting.py setup
```

```bash
python3 scripts/next_meeting.py status 2026-12-09-final
```

`setup` checks your computer. `status` prints the checklist for a meeting (the example is December's;
for a new meeting use its decision day, and if it isn't registered yet it shows how), ticks off what's done from the files in the
repo, and prints the exact next command and the earliest date it can run. The full manual steps are in
[Run the next meeting](#run-the-next-meeting) below.

**More detail:** [SPEC.md](SPEC.md) is the full specification (§6a how it is judged; §9 every decision,
D1–D49); [docs/HANDOFF.md](docs/HANDOFF.md) is the current state;
[issues](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues) #1–#24 record the work; the
original proposal is in [docs/PROPOSAL.md](docs/PROPOSAL.md).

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

## Run the next meeting

Shadow FOMC is meant to be rerun every meeting. `python3 scripts/next_meeting.py status <decision day>`
tracks these steps for you, and the `next-meeting` skill walks through them in Claude Code. Steps marked *(added by #N)* get their exact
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
