# Shadow FOMC

Project Lead: Max Haskell, max.o.haskell@vanderbilt.edu

**The background I bring** (my own words, added Dec 10, 2026): I'm a sophomore at Vanderbilt University studying Economics with
minors in Business, AI, and Italian. My background in economics and finance comes from coursework in microeconomics and
macroeconomics, as well as internships in financial services at Fidelity and State Street. I'm interested in this project because I
want to better understand the Federal Reserve's role in the economy and how economic policy influences financial markets and everyday
life.

A simulation of the Federal Reserve's rate committee (the FOMC). Each of the 12 voting members is an
AI agent built from that person's public record. Before a meeting, using only information published
before set cutoffs, the simulated committee predicts the rate decision, each vote and any dissent, the
statement's wording and the dot plot, with its reasoning and sources. Afterwards it is scored against
what actually happened and against simple guesses (the market's odds, "no change", "everyone votes
with the majority", "copy the last statement"). **Every output is a simulation, not statements by
Federal Reserve officials.**

*AI 1010 final project (solo). **Status, Dec 10, 2026:** December is scored and the peer trial passed ([record](tests/peer-trial.md)). The official prediction, committed
Dec 8 (a 1/4-point raise to 4–4.25%, 12–0, no dissents; [details](results/2026-12-09-final/pooled-d35.md)), matched
the Fed's decision exactly. [The verdict](docs/WRITEUP.md#december-9-2026): it passes the standards set before
December, but a plain single AI call did about as well. [The five decisions that mattered most](#the-decisions-that-mattered-most) come first below. **Latest tested version:** tag `final-v3` (245 tests pass:
`python3 -m unittest discover -s tests`); the December final runs ran on code `941448a`, recorded in each run's `run.json`.*

*Project consults: Nov 12, 2026 (approach approved; [the proposal as written then](docs/PROPOSAL.md)) and Dec 10, 2026 (held: counted as the project consult; the instructor asked for the testing map in [SPEC §7a](SPEC.md#7a-how-everything-is-tested-and-evaluated-what-how-why-31) and for this README to cover how it ran, the decisions and how it was correct, [#31](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues/31)).*

**Words you'll see:** *FOMC*, the Fed committee that sets the interest rate; it meets eight times a
year and announces at 2 p.m. ET on the decision day. *Dot plot*, each official's forecast of future
rates, published at four meetings a year. *Snapshot*, the folder of everything the simulation may read
for one meeting, all published before set cutoffs; *freezing* it locks it with a fingerprint.
*Blackout*, the quiet period before a meeting when officials stop speaking publicly. *Baselines*, the
simple guesses the simulation must beat. *raise_25*, a 1/4-point (0.25 percentage point) increase.
Codes like *D33* or *E8* point to a numbered decision or test in [SPEC.md](SPEC.md) (§9 and §6a).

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
5. **Fixed the standards and the honest comparisons before December (D43, D50, D51).** Pass/fail rules for every output were
   approved on Nov 29, before the final runs, and code locks the scorer to that commit. On Dec 8, before the decision, two more
   were added: a plain AI call on the same inputs as a baseline, and a rule that a tie with a baseline counts as parity, not a
   win. Both made the December verdict less flattering and more honest. On Dec 10, a stricter rule was adopted for January on: a tie on member votes no longer passes (D53). Records: [SPEC §6a](SPEC.md#6a-evaluation-d43-15),
   [34f28df](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/34f28df), [72dbdcd](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/72dbdcd), [plain-baseline score](results/2026-12-09-final/plain-baseline/score.md).

Every other decision (D1–D54; D52 is reserved for a proposal in #25), with its reason and evidence, is in [SPEC §9](SPEC.md#9-decisions); for example, skipping the
rehearsal's committee stage to spend tokens on real runs (D37).

## How it works

One meeting, start to finish (details in [SPEC §5](SPEC.md#5-meeting-run)):

1. **Collect and freeze the inputs.** Scripts gather the Fed's last statement, minutes and dot plot, 12 months of votes, each
   voter's speeches, economic data from FRED, and the market's odds (recorded by hand), all dated before set cutoffs. The folder is then
   frozen with a fingerprint, so nobody (including the agent) can add anything later.
2. **Twelve member agents.** Each voter is a separate AI agent with a profile built from that person's public record. Each
   reads only its own evidence packet and gives its view of the economy and its preferred move, citing its sources.
3. **The Chair's proposal and the vote.** A fixed rule (D33) turns the 12 preferences into one proposal; each member votes,
   and anyone who prefers something else dissents.
4. **The statement and the dots.** A writer agent edits the Fed's previous statement (not a rewrite); at dot-plot meetings each
   member gives its rate forecasts.
5. **Repeat and combine.** The committee runs 2–3 times because AI output varies; a rule fixed in advance (D35) pools the runs
   into one official prediction. The same inputs also go to one plain AI call with no committee, as a baseline (D50).
6. **Publish, then score.** Everything is committed to GitHub before 2 p.m. ET on decision day. After the Fed announces, the
   actual outcome is collected into a *later* snapshot and the prediction is scored against it and against simple guesses.

## How December ran

| When | What happened | Record |
| --- | --- | --- |
| Nov 11–12 | Proposal written; consult approved the approach; issues #1–#13 opened before the work | [proposal](docs/PROPOSAL.md), [issues](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues?q=is%3Aissue) |
| Nov 14–15 | Practice runs on two past meetings (September, October); October's failure replaced the Chair rule (D32 → D33) | [Sep score](results/2026-09-16/run-1/score.md), [Oct score](results/2026-10-28/run-1/score.md) |
| Nov 29 | Pass/fail standards (E1–E9) approved before the final runs; two early December runs pushed | [SPEC §6a](SPEC.md#6a-evaluation-d43-15), [34f28df](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/34f28df), [early prediction](results/2026-12-09-early/pooled-d35.md) |
| Dec 7 | Final inputs frozen (data through Dec 7) | `data/snapshots/2026-12-09-final/FROZEN.json` |
| Dec 8, 3:39 p.m. ET | Three final runs and the official prediction pushed: a 1/4-point raise, 12–0, no dissents | [e9d32a9](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/e9d32a9), [official prediction](results/2026-12-09-final/pooled-d35.md) |
| Dec 8, 8:59 p.m. ET | Plain-AI baseline pushed (same inputs, no committee) | [765c691](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/765c691), [its prediction](results/2026-12-09-final/plain-baseline/prediction.json) |
| Dec 9, 2 p.m. ET | The Fed raised by 1/4 point to 4–4.25%, 12–0, no dissents | Fed statement, collected into `data/snapshots/2027-01-27/` |
| Dec 9, afternoon | Every run and the baseline scored; verdict written; scorer lock confirmed unchanged | [December report](results/2026-12-09-final/december-report.md), [verdict](docs/WRITEUP.md#december-9-2026), [2e328a2](https://github.com/vanderbilt-ai-studies/shadow-fomc/commit/2e328a2) |
| Dec 9, evening | Peer trial: passed on the third trial (4 min 30 s); the two earlier trials are kept | [tests/peer-trial.md](tests/peer-trial.md) |

Every run's inputs, code commit and raw output are listed in [results/INDEX.md](results/INDEX.md).

## How it did: was it correct?

**December, the live test** (prediction committed Dec 8; the Fed decided Dec 9):

| | Predicted | What happened | Correct? |
| --- | --- | --- | --- |
| Rate | +1/4 point, to 4–4.25% | +1/4 point, to 4–4.25% | Yes (but the market had 94.9% on it, so no edge over the market) |
| Vote | 12–0 | 12–0 | Yes (ties "everyone votes with the majority") |
| Dissents | none | none | Yes (but with no dissents, dissent-calling wasn't really tested) |
| Statement | changed the vote line, the rate sentence, the dissent sentence | those three plus one real wording change | 3 of 4 changes, none wrong (beat copying the last statement) |
| Dots (median, 12 voters of 18) | this year 4.125%; next year 4.375% | 4.1%; 4.6% | Close: average miss 0.156 points vs 0.225 for repeating the last projections (which was exact on this year) |

The scored detail and the earlier practice meetings:

- **Rate decision:** right at both backtest meetings, but so was market pricing (90.7% and 83% on
  the actual outcome), so no added value over the market is shown ([write-up](docs/WRITEUP.md#backtest-results)).
- **Dissents and votes:** the model ties the best simple baseline on member votes and edges it on
  Brier score at both meetings, by a small margin; in October it named Hammack but also a false
  dissent (Logan) and missed Cook.
- **Statement:** closer to the Fed's real edits than copying the last statement at both meetings.
- **Dots:** September's 12-voter median was slightly *worse* on average than repeating the last
  projections (0.356 vs 0.350 points), a partial comparison (12 voters vs 18 participants).
- **December (the clean test):** the official prediction, committed Dec 8 from 3 final runs, was a 1/4-point
  hike, 12–0, no dissents. The Fed did exactly that. Against the standards in [SPEC §6a](SPEC.md#6a-evaluation-d43-15):
  - **Rate:** right, but the market had 94.9% on it, so this is parity, not an edge.
  - **Votes:** 12 of 12, which only ties "everyone votes with the majority".
  - **Statement:** closer than copying the last one (0.92 vs 0.787). But its edits were the ones implied
    by the rate call, and it missed the Fed's one real wording change.
  - **Dots:** closer than repeating the last projections (average miss 0.156 vs 0.225 points; partial).
  - **Plain-model baseline:** one call to the same model passed the same rate, votes and statement tests,
    at about 1/8 the cost of one committee run. A second call, made after the fact for spread, landed the same way
    ([#34](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues/34)).
  - **Not tested:** nobody dissented, so dissent-calling, the part the project exists for, wasn't tested
    ([verdict](docs/WRITEUP.md#december-9-2026), written by the agent at my request).
- **Reasoning grounded (E8): not met** in 2 of 3 final runs. My reads found the simulated Warsh, in two
  separate runs, building his case on a test his cited quotes don't contain ([calibration sheet](tests/reasoning-grader-calibration.md)).
  The cause, found Dec 10: the test is real Warsh wording quoted in his profile, but missing from the evidence he
  could cite. A fix (a member rule plus a check script) was retested after the fact on the same inputs: profile
  wording presented as cited went from 2–3 per run to 0 in three calls, and my reads marked all three retests yes ([#32](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues/32),
  [record](tests/e8-retest-32.md)). December's E8 result stands.

**Limits:** two backtest meetings and one live meeting are a small sample; profiles were written in November with
hindsight; non-dissenters' preferences can't be observed; market numbers come from news reports of
FedWatch, some stale; the January 2027 voter rotation isn't automated yet (deferred future work, [#25](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues/25), kept open) ([SPEC §10](SPEC.md#10-known-limitations)).

## How we know it's correct

Being right once could be luck or leakage, so correctness is checked several ways (the full map, with what, how and why for each,
is [SPEC §7a](SPEC.md#7a-how-everything-is-tested-and-evaluated-what-how-why-31)):

- **245 automated tests** (`python3 -m unittest discover -s tests`) check every collector, the runner and the scorer offline,
  including checks that must fail on bad input: a deliberately late item is rejected, and the scorer's self-check must give the
  real outcome a perfect score.
- **Compared, not just checked:** every output is scored against simple guesses (the market, no change, everyone
  votes with the majority, copy the last statement, repeat the last projections) and against one plain AI call on the same inputs;
  a tie counts as parity, not a win (D50, D51).
- **No hindsight in the inputs:** every snapshot is frozen with a hash before its runs; each run
  records the hash it read (E1).
- **The scorer can't drift:** the scoring files are fingerprinted at the commit where the
  evaluation standards were approved; `tests/test_scorer_lock.py` fails if any changes, and the
  December report prints the lock status (`python3 scripts/scorer_lock.py check`, #18).
- **Past runs can't change:** every committed run output (member answers, predictions, statements,
  run records) is listed with its fingerprint in `tests/results-lock.json`; `tests/test_past_results.py`
  fails if one is edited or deleted. New meetings only add entries (`next_meeting.py lock-results`).
- **Sources are checked before they're needed:** `python3 scripts/next_meeting.py check-sources` confirms
  the Fed calendar, Board feeds, each bank's speech page and FRED still respond as the collectors expect.
  Run it a week before each blackout; a failure gets an issue before any fix.
- **Three kinds of grader:** code for exact checks (citations resolve, votes, statement diff),
  a model grader for judgment (does each member's view follow from the evidence it cites?, #17)
  and a person where only a person can judge (my E8 reads, the peer trial). The model grader is a
  different model from the members, sees only what each member saw, and is tested with planted
  mismatches it must catch; its agreement with my own reads is recorded in
  [tests/reasoning-grader-calibration.md](tests/reasoning-grader-calibration.md).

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
| `pooled-d35.md` | The official prediction when there are several runs (for December: `raise_25`, a raise to 4–4.25%), and each member's chance of dissenting, in percent |
| `run-<n>/transcript.md` | One run, member by member: preferred move, reasons, cited sources |
| `run-<n>/statement.md` | The simulated statement (and `statement.diff`, its edits to the last one) |
| `run-<n>/score.md` | The score against what happened and the simple guesses (after the meeting) |
| `run-<n>/run.json`, `tokens.json` | The exact inputs (frozen data fingerprint, code version) and cost |

The two practice meetings re-run after the fact are `results/2026-09-16/` and `results/2026-10-28/`;
the live test is `results/2026-12-09-final/`. What was learned is in [docs/WRITEUP.md](docs/WRITEUP.md).

### 3. Run it for the next meeting (a few hours, spread over the week before a meeting)
**You need:** a copy of this public repository (`git clone https://github.com/vanderbilt-ai-studies/shadow-fomc`); a Mac (one step reads PDF transcripts with a Mac tool);
Python 3.9 or newer; a free [FRED API key](https://fred.stlouisfed.org/docs/api/api_key.html) for
economic data; and [Claude Code](https://claude.com/claude-code), which runs the 12 simulated members
(about 900k tokens per committee run; 1–3 runs per meeting).

**Which meeting is next:** December 2026 is run and scored. The next one is
**January 26–27, 2027**, decision day January 27, no dot plot (tentative on the
[Fed calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) as of Dec 8, 2026;
check it before you start). Its snapshot is named after the decision day: `2027-01-27`. It was registered on
Dec 9 to hold December's outcome for scoring, so step 1 is already done; its Fed records will be recollected later.
`python3 scripts/next_meeting.py next` always prints the next meeting and its key dates, from
[data/fomc-calendar.json](data/fomc-calendar.json) (add each new year's dates there when the Fed publishes them).
January is when four voting seats rotate: new voters need profiles first ([docs/NEW-MEMBER.md](docs/NEW-MEMBER.md)).

**What costs what:** steps 1–9 (collecting and freezing the inputs) cost nothing but time. Step 10, the
committee runs, uses about 900k Claude tokens per run. Some steps can only happen on certain days (for
example, speeches after the blackout starts); `status` tells you when.

**Easiest:** open this folder in Claude Code and say **"run the next meeting"**. It follows
[.claude/skills/next-meeting/SKILL.md](.claude/skills/next-meeting/SKILL.md): checks your setup,
tells you which step you're on, runs each step, and stops to ask you before anything that costs a lot
or can't be undone (market odds, freezing the inputs, each committee run, publishing).

**By hand:** three commands tell you everything:

```bash
python3 scripts/next_meeting.py setup
```

```bash
python3 scripts/next_meeting.py next
```

```bash
python3 scripts/next_meeting.py status 2027-01-27
```

`setup` checks your computer. `next` names the next meeting. `status` prints the checklist for a meeting (for January, it first shows
how to register it; try `status 2026-12-09-final` to see a finished one), ticks off what's done from the files in the
repo, and prints the exact next command and the earliest date it can run. The full manual steps are in
[docs/RUN-NEXT-MEETING.md](docs/RUN-NEXT-MEETING.md).

**More detail:** [SPEC.md](SPEC.md) is the full specification (§6a how it is judged; §9 every decision,
D1–D54); [docs/HANDOFF.md](docs/HANDOFF.md) is the current state;
[issues](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues) #1–#34 record the work; [results/INDEX.md](results/INDEX.md) names every run's inputs, code commit and raw output; the
original proposal is in [docs/PROPOSAL.md](docs/PROPOSAL.md).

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
[overview](tests/artifact-screenshots/walkthrough/p8-overview.jpg), [December live test](tests/artifact-screenshots/walkthrough/d46-1-december-desktop.jpg), [how it is judged](tests/artifact-screenshots/walkthrough/d46-2-judged-phone.jpg), [how results are kept honest](tests/artifact-screenshots/walkthrough/d46-3-honest-phone.jpg), [opening answer](tests/artifact-screenshots/walkthrough/d47-1-opening-answer.jpg), [December committee](tests/artifact-screenshots/walkthrough/d47-2-december-committee.jpg), [what testing caught](tests/artifact-screenshots/walkthrough/d47-4-testing-caught-phone.jpg). December, after the decision: [scored opening](docs/demo/12-december-scored-opening.jpg),
[decision](docs/demo/13-december-scored-decision.jpg), [votes and statement](docs/demo/14-december-scored-votes-statement.jpg), [verdict](docs/demo/15-december-verdict.jpg).

## Data notice

Shadow FOMC collects only public information and stores nothing about the people who use it. The
page has no forms and keeps nothing in the browser.

- **Anthropic (Claude Code; Claude Opus 5.5 and Claude Sonnet):** every prompt, evidence packet, and repository file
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
- **What I don't know:** for FRED, the Fed and news sites, GitHub, claude.ai and Google Fonts, I don't know
  how long they keep request logs (IP address, time, what was requested) beyond their published policies.

## Credits

Public records and speeches: the Board of Governors of the Federal Reserve System and the Federal
Reserve Banks of New York, Philadelphia, Cleveland, Minneapolis, and Dallas. Economic data:
FRED® and ALFRED®, Federal Reserve Bank of St. Louis (this product uses the FRED® API but is not
endorsed or certified by the Federal Reserve Bank of St. Louis). Market probabilities: CME Group's
FedWatch tool as reported by 247 Wall St, Norada Real Estate, and StockTwits (via Yahoo Finance),
each linked in `data/market-pricing.csv`. Fonts: IBM Plex Mono and Public Sans (SIL Open Font
License). PDF text extraction uses Apple's PDFKit.

## AI use

- **Tools and models:** Claude Code (desktop app).
  - **Claude Opus 5.5:** all development (every commit is co-authored); the simulated members and
    statement writer (one subagent per call, each reading only its own packet); the plain-model baseline
    (`claude-opus-5-5`, recorded in its `run.json`); and web research (Fed pages, market reports).
  - **Claude Sonnet:** the E8 model grader (D44; a different model from the members on purpose) and the
    simulated practice reader in `tests/peer-trial.md` (which doesn't count for E9). The exact Sonnet
    version isn't recorded in those files.
  - **Fresh-context subagents** (model not recorded) did the fresh-reader checks in `tests/readability-check*.md`.
  - Committee `run.json` files from before the model field was added don't name the model; those members
    ran on Opus 5.5 ([results/INDEX.md](results/INDEX.md)).
- **What I asked it to do:** draft and implement the issues, write the collection scripts,
  checks, scorer and page, run the committee, and draft documentation including this README.
- **Verdict:** at my request (D48), the agent writes the December verdict against the standards from the
  scores alone, labeled as agent-written; I do the checks only a person can (the E8 reads, the peer trial).
- **What I kept, changed, or rejected:** I approved every issue, decision, freeze, and committee
  run; I corrected the agent's choices where the evidence said so (the five decisions in "The decisions that mattered most", the
  topic calls in `data/topic-calls.json`, the hand checks in `tests/spot-checks.md`, and the AC4
  judgment in `tests/member-pilot.md`), and rejected refitting profiles after October.
- **Validation:** the agent's work counts only where a test or result shows it: `tests/` (unit tests,
  `verification-report.md`, hand checks) and `results/` (scored runs against baselines).
