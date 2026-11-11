# Shadow FOMC

*AI 1010 final project proposal · Status: **Set up** (proposal drafted, consult not yet held)*

A reusable multi-agent simulation of the Federal Reserve's Federal Open Market Committee.
Each of the 19 participants (12 voting) is an agent built from that person's public record.
Given only the information available before the blackout period, the committee holds a mock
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

The real test is the **December 8–9, 2026 meeting**. I will freeze inputs at the start of the
blackout (**November 28**) and publish the prediction before the decision is announced on
December 9. That is a genuinely out-of-sample result nobody can fit after the fact.

## The opportunity

Without AI, modeling individual policymakers means hand-reading hundreds of speeches and
building a separate judgment for each person. Language models make it possible to give each
participant an agent that reasons from their own words and positions, and to have those agents
deliberate. They can also do what this task actually requires — edit last meeting's statement
sentence by sentence — rather than only predicting a rate.

My contribution is the design of the meeting, the choice of what goes into each agent, and the
judgment about what counts as a good prediction. *(To add in my own words: my background with
Fed policy and why this matters to me.)*

## The approach

- **Agents:** one per participant, each with a profile built from public sources —
  speeches, congressional testimony, press conference remarks, and dissent history from
  federalreserve.gov and the regional bank sites.
- **Inputs:** the economic data and Fed communication available before each meeting's
  blackout, saved as a dated snapshot so every run uses only what was knowable at the time.
- **Meeting:** structured rounds mirroring the real one, ending in a recorded vote, dissent
  statements, an edited statement (shown as a diff against the previous one), and a dot plot.
- **Backtest:** run on the 2026 meetings before December using only pre-meeting information,
  then save results so each future meeting adds to the track record.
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

1. **Scale:** is 19 agents realistic for this timeline, or should I start with the 12 voters
   and add non-voters (who still submit dots) later?
2. **Contamination:** how should I handle the model knowing past outcomes? Is the check above
   enough, and how much weight should backtests get versus the live December prediction?
3. **Success bar:** is beating the copy-last-statement baseline a strong enough measure, and
   how should I score statement wording (sentence-level changes, edit distance, or human judgment)?
4. **Timing:** with the blackout on November 28 and the project due December 11, what is the
   right minimum for the frozen December run?

## Still to fill in

- Weeks and realistic hours per week I can put in
- Which model/API access I have and any usage budget
- My own background and motivation (see *The opportunity*)

## Plan

**Set up** (now): proposal → board entry → consult. **Build** (after the consult): `SPEC.md`,
`CLAUDE.md`, bounded issues, one meeting end to end. **Test and improve**: backtests against
baselines, contamination check, frozen December prediction, and comparison with the actual
decision on December 9.
