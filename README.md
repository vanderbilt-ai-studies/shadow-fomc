# Shadow FOMC

*AI 1010 final project · Status: **Set up → Build** (consult held, plan approved)*

A reusable multi-agent simulation of the Federal Reserve's Federal Open Market Committee.
Each participant is an agent built from that person's public record, starting with the 12
voting members and growing to all 19.
Given only the information available before each meeting, the committee holds a mock
meeting and produces a vote, dissents, a new statement, and a dot plot — with the reasoning
behind each.

**Specification:** [SPEC.md](SPEC.md) (draft) — inputs and cutoffs, the meeting run, scoring,
and acceptance criteria.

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
