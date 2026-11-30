# Readability and coverage check 2 (#23, D47), 2026-11-30

**Reviewer:** a fresh-context agent with no project history. It read the rendered text of every
screen for two meetings (October, and December early), with every collapsible section opened. It
also read the README and the write-up to judge whether the page represents the whole project.
**Two lenses:** a smart college student who has never followed the Fed, and a grader checking coverage.
**Overall judgment (reviewer):** "unusually honest". Two problems stood out. A newcomer couldn't find
the headline answer on the first two screens. The page also told readers the past meetings were
predicted "before they happen". The reviewer said to fix findings 1–8 first.

Findings are summarized, most important first; "Outcome" is what changed (commit in #23).

| # | Finding (summary) | Outcome |
| --- | --- | --- |
| 1 | The answer isn't on screens 0–1 | **Fixed:** a "So far" line on the opening screen, generated from the result cards (rate right at both past meetings but so was the market; votes only tied the majority guess; statement beat copy-last; the December early prediction) |
| 2 | "Before it happens" overstates the past meetings | **Fixed:** intro says December is predicted beforehand and two past meetings were re-run afterwards as practice; picker labels "past meeting, re-run" / "early prediction"; every screen carries a one-line role note (past re-run: "not a clean test") |
| 3 | October's ✓ hides that the rule was picked after October | **Fixed:** the tally summary on past meetings says the majority rule was adopted after the older rule got a past meeting wrong, so past meetings aren't a fair test of it |
| 4 | Dots called unscored and scored at once | **Fixed:** the note under the dot plot comes from data per meeting: scored / scored after the decision (December, partial) / comparison only (no new plot) |
| 5 | Votes card badge contradicts numbers; omits the false dissent | **Fixed:** badge "mixed"; text: fresh runs 22 of 24, the same as the majority guess; first batch 21 vs 22, baseline ahead; named 1 of 2 real dissenters, missed 1, named 1 who didn't dissent. Names stay in the walkthrough, where they're labeled Simulated/Actual (D39 rule) |
| 6 | "Decisions" text had Logan backwards | **Fixed:** "In speeches, the real Logan called for more rate rises but didn't dissent… the real Cook said little and did dissent. The simulation got both backwards." Test added |
| 7 | Early / final / official / headline mixed up | **Fixed:** one vocabulary: "early prediction" vs "official prediction"; December card titled "Early prediction (official one comes from the final runs)"; every December screen says the early one isn't graded |
| 8 | Internal codes (D-numbers, E1–E9, hashes, commit ids) | **Fixed:** removed from page text ("Test 1"…"Test 9", "fingerprint matches", "saved to the public project history on Nov 29"); a test fails if codes return |
| 9 | Vote headline leads with a weak number | **Fixed:** "Simulated 10–2, real 10–2: 1 of 2 real dissenters named (Hammack), 1 named wrongly (Logan)" |
| 10 | Statement headline counts edits but not matches | **Fixed:** "changed 3 sentences…, 3 of them ones the Fed also changed; the Fed changed 4…". Official grade question: the standard (§6a) uses precision/recall *and* similarity; unchanged |
| 11 | Brier unexplained | **Fixed:** row label explains it (0 is perfect; always guessing 50% scores 0.25) |
| 12 | Limits buried, missing the biggest ones | **Fixed:** "Limits in brief" beside the results (small sample, profiles written later, news-report market odds some days old, agents kept apart only by instructions, December is the clean test) |
| 13 | Reasoning-grader result overstated | **Fixed:** status adds how many stated reasons go partly beyond the cited lines; owner reads shown as "3 members per final run, after Dec 8" until done |
| 14 | "What testing caught" missing | **Fixed:** new overview section (CPI shutdown gap, short evidence, Chair rule failure, grader attempt 1, hand-found display error) |
| 15 | Dots card hides meeting and average | **Fixed:** "September only: closer on 2 of 4 years; average miss 0.356 vs 0.350 points… slightly worse on average" |
| 16 | Raw markdown; citation numbers fuse with figures | **Fixed:** bold/italic rendered, label line dropped from member text; citation markers bracketed ([10]) |
| 17 | Who chairs isn't explained | **Fixed:** committee screen: "Kevin Warsh chairs the committee and John C. Williams is Vice Chair. Simulated members sometimes mention roles they held earlier." (from the snapshot roster) |
| 18 | "Collects nothing" not quite true (Google Fonts) | **Fixed:** notice says the page stores nothing about you and its fonts load from Google, which sees your IP address; "market odds copied by hand from news reports" |
| 19 | Which December run is shown; phrase cut off | **Fixed:** "Showing run 1 of 2; the prediction combines every member's preference across all 2 runs"; card says "…22 of 24 simulated member preferences were for it" |
| 20 | Stale "Show actual vote" helper on December | **Fixed:** caption depends on whether an actual vote exists |
| 21 | Inputs: "own words stop earlier" false for December early; speakers; dates | **Partly fixed:** the cutoff sentence depends on the meeting; the role line says what the final runs add. Speaker names on speech titles and the "figures as known on" wording: **not changed** (low impact) |
| 22 | Range notation; "absolute majority"; repeated counts | **Partly fixed:** ranges show decimals too ("3-3/4 to 4 percent (3.75%–4%)"); "absolute majority" → "more than half wanted it". The doubled count on the tally chart: **not changed** |
| 23 | Repetition; method line tagged ACTUAL; empty dot panels | **Partly fixed:** method line now labeled "How it's graded"; empty dot panels collapse to one line. Summary lines that repeat the headline: **not changed** (they carry the Simulated/Actual labels the headline lacks) |
| 24 | Glossary gaps | **Fixed:** SEP, Desk survey, reaction function, firming/easing, neutral rate, output gap, term premium, guidance dissent, batch vs fresh run added (bp was already there) |
| 25 | Scoreboard and honesty items unexplained | **Fixed:** memorization column says what the model guessed and that the test can detect memory; bundles and runs named; "Baselines that tie or beat the simulation are shown, not hidden"; tokens explained in plain words |

**December "How it scored" screen** (my own addition in #23): instead of only "Scores pending", it
now shows what will be compared on decision day: each simulated answer beside its baselines, with
the Actual column left for the decision.
