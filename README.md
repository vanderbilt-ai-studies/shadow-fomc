# Shadow FOMC

*AI 1010 final project proposal · Status: **Set up** (proposal drafted, consult not yet held)*

A reusable multi-agent simulation of the Federal Reserve's Federal Open Market Committee.
Each of the 19 participants (12 voting) is an agent built from that person's public record.
Given only the information available before each meeting, the committee holds a mock
meeting and produces a vote, dissents, a new statement, and a dot plot — with the reasoning
behind each.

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

## The approach

- **Agents:** one per participant, each with a profile built from public sources —
  speeches, congressional testimony, press conference remarks, and dissent history from
  federalreserve.gov and the regional bank sites.
- **Inputs, with two cutoffs per meeting:** Fed communication up to the start of that meeting's
  blackout, and economic data up to the night before the meeting. Each run uses a dated
  snapshot so it only sees what was knowable at the time. Backtests use the same rule.
- **Meeting:** structured rounds mirroring the real one, ending in a recorded vote, dissent
  statements, an edited statement (shown as a diff against the previous one), and a dot plot.
- **Tools:** the agents run through Claude Code on my course Teams seat, so there is no
  separate API cost; runs are limited by the seat's usage limits. Running automatically through
  the API, with a spending cap, is a possible later upgrade for rerunning every meeting.
- **Backtest:** run on the 2026 meetings before December, then save results so each future
  meeting adds to the track record.
- **Early demonstration (after the consult):** one full past meeting run end to end, so I can
  see whether the agents differ from each other in sensible ways and whether the statement
  edits look like what the Fed actually does.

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

**Biggest risk — the model may already know what happened.** Backtests on past meetings could
look good because the model remembers the outcome, not because the simulation works. I plan
to check this by asking the model to recall each meeting's outcome with no inputs, comparing
backtest accuracy on meetings before vs. after its training cutoff, and treating the December
prediction as the only fully clean test.

## Responsibility

These agents simulate real public officials. Every output will be labeled as a simulation,
agent text will never be presented as something a participant said, and profiles will use
only public sources with links.

## Questions for the consult

1. **Scale:** is 19 agents realistic for this timeline and the seat's usage limits, or should I
   start with the 12 voters and add non-voters (who still submit dots) later?
2. **Contamination:** how should I handle the model knowing past outcomes? Is the check above
   enough, and how much weight should backtests get versus the live December prediction?
3. **Success bar:** is beating the copy-last-statement baseline a strong enough measure, and
   how should I score statement wording (sentence-level changes, edit distance, or human judgment)?
4. **Timing:** freezing data the night of December 7 leaves about a day and a half to run and
   publish before the 2 p.m. decision on December 9, and two days after it to compare and write
   up before the December 11 deadline. Is that the right tradeoff, or should I freeze earlier
   and keep a later-data rerun as a secondary result?

## Time and timeline

About 3.5 weeks after the consult, at roughly *[hours per week — to fill in]*, with less
over Thanksgiving.

| When | What |
| --- | --- |
| After the consult | `SPEC.md`, `CLAUDE.md`, bounded issues; one past meeting end to end |
| By November 28 | Participant profiles built; Fed communication frozen as the blackout begins |
| Thanksgiving week (lighter) | Backtests on earlier 2026 meetings; contamination check |
| Night of December 7 | Economic data frozen (includes early-December jobs report); final run |
| By December 9, before 2 p.m. | Prediction published and committed |
| December 9–11 | Compare with the actual decision, statement, and dots; write up and submit |
