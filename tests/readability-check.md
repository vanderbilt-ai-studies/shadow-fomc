# Readability check (D41)

A fresh subagent with no project context read the walkthrough (local copy, same content and data as the private artifact) as a smart student who knows nothing about the Fed, and listed every point of confusion. Its report is kept verbatim below, followed by what changed for each point. Date: 2026-11-16.

*Simulation — not statements by Federal Reserve officials.*

## Fixes, point by point (before → after)

| # | Confusion (before) | After | Status |
| --- | --- | --- | --- |
| 1 | A single "interest rate" vs. a range in fractions | Intro and Step 1 caption say the FOMC sets a quarter-point-wide target range, not a single rate; "target range" is tap-to-define | Fixed |
| 2 | Developer metadata in the footer | Footer shows only the simulation label; generation details moved to Explore further → About this page | Fixed |
| 3 | Definition boxes split sentences | Definitions open as overlays anchored to the word (kept on screen at 375px); tap elsewhere or Esc closes | Fixed |
| 4 | "Futures", a real-estate site as source, "cutoff" before it's explained | Market line reads "traders' bets in interest-rate futures"; "futures" and "cutoff" tap-to-define there. The source name is the real source and stays | Fixed (source unchanged) |
| 5 | Two units (1/4 point, 25 bp, "+25") | Moves written as 1/4 point everywhere; "25 basis points" given once in brackets; bar labels now "+1/4" | Fixed |
| 6 | Two dates on a data card; ticker codes | "Published <date>" label; ticker codes removed; second date reads "figures as known on <date>" | Fixed |
| 7 | "Locked" vs "not frozen yet" vs "frozen" | Stamp says "Cutoffs applied"; caption says the backtest bundle was checked against the cutoffs but not formally frozen (or "frozen" when it is); overview says "cut off before the meeting" | Fixed |
| 8 | Why members' words stop earlier; "quiet period" | Step 2 caption explains the quiet period, tap-to-define | Fixed |
| 9 | Unlabeled color swatches | Legend labels every swatch (cut 1/2 … raise 1/2) between Dovish and Hawkish | Fixed |
| 10 | Raw citation codes in prose; an off-topic-looking source | Citations become numbered footnotes with a numbered source list (speaker named). A note says the simulation chooses its own citations and a citation is not a check that the source supports the point. The cited source itself is the simulation's output and is not changed | Partly (display fixed; citation choice is model output, reported as is) |
| 11 | "Dissent odds" for someone who prefers the proposal | Step 3 caption: preferring another move is not voting no; dissent odds = simulated chance of voting no. Seat panel says "Simulated chance of voting no on Hold" | Fixed |
| 12 | First-person text reads like a real quote; reasoning vs preference | Seat panel and go-rounds are marked "(AI-written)"; the text itself is model output and is unchanged | Partly (labeled; content unchanged) |
| 13 | "Simulated view of the simulated Barr" | "Simulated · Barr's view (AI-written)" | Fixed |
| 14 | D32/D33 jargon; "broadest support" with 4 of 12 | D-numbers removed from the walkthrough; the old rule is described as "pick the move the fewest would vote against" (a rule we dropped) | Fixed |
| 15 | "Voting rule" never introduced | "voting rule" and "second call" are tap-to-define on the vote step and in the glossary | Fixed |
| 16 | Tags overlap seats; text says rings; button label doesn't change | Per-seat actual tags removed (rings + a Member/Simulated/Actual table instead); text matches; button toggles to "Hide actual vote" | Fixed |
| 17 | Which way the real dissent went | Actual column reads e.g. "dissent (wanted a 1/4-point rise)" | Fixed |
| 18 | Seat order changes between meetings | Seats follow the roster order for every meeting | Fixed |
| 19 | Prefer hold, vote yes on a raise | Vote caption: members usually vote yes even when they'd prefer another move; only a dissent shows disagreement | Fixed |
| 20 | "Changed 3 sentences" vs 4 visible changes | Headline now: "rewrote 3 of the previous statement's sentences and added 1; the Fed rewrote 4 and added 1" (same counts, now explicit) | Fixed |
| 21 | Statement terms not tappable | Statement caption lists federal funds rate, dual mandate, ample reserves as tap-to-define terms | Fixed |
| 22 | Who is "the statement writer"? | "an AI statement writer" | Fixed |
| 23 | "The last row checks the dot plot" with no such row | That sentence appears only when a dot-plot row exists | Fixed |
| 24 | "Three baselines" but five, with two names each | All baselines listed once with one name each (market pricing, no change, everyone votes with the majority, last meeting's dissenters dissent again, copy the last statement, repeat the last projections) | Fixed |
| 25 | Is 0.134 vs 0.139 meaningful? What is similarity? | Verdict says "slightly closer … (a small margin)" when the gap is small; statement row labeled "share of words matching the actual statement, in order (0 to 1)" | Fixed |
| 26 | "Stored round" vs "fresh runs" | Explained once: each past meeting was simulated twice (an earlier batch and one fresh full run); card text uses those words | Fixed |
| 27 | Dots, horizons, 12 vs 18 appear only at the end | Dots card and row say only the 12 voters are simulated but every participant submits a forecast; "participants vs. voters" in the glossary | Fixed |
| 28 | Is there a December prediction? | Card says "Not made yet … will be committed before the 2 p.m. ET announcement on December 9, 2026" | Fixed |
| 29 | "What's built" means little to readers; "Claude skills" | Moved after the results and key finding, with a line explaining it and what Claude skills are | Fixed |
| 30 | Meeting switcher on the overview does little | Switcher hidden on the overview; Explore further names the meeting it shows and says to switch from any step | Fixed |
| 31 | Codes and jargon in full reasoning | Numbered footnotes; "go-round" explained in the section title; a Glossary section defines PCE, CPI, core, restrictive, SEP and the rest | Partly (model text unchanged; terms defined) |
| 32 | Logan's text says she'd dissent; real vote was yes | Rows where simulated and actual votes differ link to Limits ("Why can this happen?") | Fixed |
| 33 | Sources lack speaker names | Speaker added from the citation id (e.g. "Hammack: Trimming the Sails …") | Fixed |
| 34 | "Summary of Economic Projections" undefined | Tap-to-define, with "four times a year" | Fixed |
| 35 | Backtest table headers (D2, D35, stale, memorization) | Headers: Market pricing, Both runs combined, Member votes right, Dissent odds error (Brier), Statement word match, Did the AI already know?; a note explains "both runs combined" (12 × 2 = 24); "stale" → "a few days old"; probe → "no sign it did" | Fixed |
| 36 | "Profiles written with November knowledge" sounds like cheating | Limits opens with a plain note: the AI never saw outcomes as inputs, but profiles were written after these meetings, so some hindsight could creep in; that's why December is the real test. SPEC's wording is unchanged below it | Fixed |

Terms the reader looked up are now in the tap-to-define glossary and the Glossary section: futures, quiet period, federal funds rate, dual mandate, ample reserves, PCE/CPI/core, restrictive, Summary of Economic Projections, go-round, voting rule, second call (term premium is defined only implicitly; it appears only inside one simulated member's text).

No numbers changed. Points 10, 12 and 31 concern the simulated members' own text; that text is model output and is shown as is, now labeled AI-written with numbered sources.

---

## The reader's report (verbatim)

### Fresh-reader report

#### Overall
Mostly yes. The intro and the 8-step structure made the story easy to follow: AI copies of 12 real Fed officials read only public material from before the meeting, "meet", vote and write a statement, and then get graded against the real outcome. The main point I took away was "it got the rate decision right, but so did the market, so no edge yet; it reads members' preferences reasonably well but is bad at guessing who dissents." I could always tell simulated from real thanks to the SIMULATED/ACTUAL tags. I got lost in the last two screens (scoring and Overview). They are full of internal labels (D32, D33, D35, "stored round", "fresh runs", "pooled", "memorization probe"), and the explanation of why someone who *prefers* a raise still votes *yes* on a hold is never stated directly.

#### Confusion points
1. **Intro** — "3-3/4 to 4 percent" (first seen on Step 1) — The intro says the FOMC decides "the interest rate," but Step 1 suddenly shows a *range*, written as fractions. I didn't know why a single rate is a range. — Say on the intro or in Step 1's heading that the Fed sets a 1/4-point-wide range, not a single number.
2. **Intro** — footer "Generated 2026-11-16T…from results at code version 4242c68" — It looks like developer metadata, and it made me wonder whether the page was finished. — Move it somewhere less visible, or drop it.
3. **Step 1 (The question)** — tap-to-define boxes — Each definition box opens *in the middle of the sentence*, which splits "What you're looking at: the target range … the FOMC was deciding on…" into fragments. A lone "." ends up on its own line after the basis-point box. I had to reread the sentence to put it back together. — Show definitions as a popover, or below the whole sentence.
4. **Step 1 (The question)** — "futures prices implied 83%… (CME FedWatch as reported by Norada Real Estate…)" — I don't know what futures are or why a real-estate site is the source for a Fed probability. "Several days before the data cutoff" uses "cutoff" before it is explained. — Add one plain line: "traders' bets implied an 83% chance"; define "cutoff" here or move it to Step 2.
5. **Step 1 (The question)** — "Raise 1/4 point" next to "Moves come in steps of 25 basis points" — There are two units for the same thing on one screen (1/4 point and 25 bp), and later "+25" too (Step 4). — Pick one unit, or say "1/4 point (= 25 basis points)" once.
6. **Step 2 (The inputs)** — "2026-10-14 / CPI inflation (CPIAUCSL) as of 2026-10-26" — The card has two different dates, and I couldn't tell which one counts for the cutoff. The ticker codes (CPIAUCSL, CPILFESL, DGS10) mean nothing to me. — Label the dates ("published Oct 14, downloaded Oct 26") and drop the codes or put them in small print.
7. **Step 2 (The inputs)** — "LOCKED · WORDS THROUGH OCTOBER 16 · DATA THROUGH OCTOBER 26" vs. "The snapshot is then checked against its cutoffs (not frozen yet)", plus the Overview's "public inputs, frozen at the cutoff" — The page says "locked" but then "not frozen yet", and the Overview says "frozen". I couldn't tell whether the inputs were fixed or not. — Use one word and say plainly what state it is in.
8. **Step 2 (The inputs)** — two cutoffs (Oct 16 for words, Oct 26 for data) — I didn't know why members' words stop earlier. The definition mentions a "quiet period", which is not explained. — Add one clause: "Fed officials stop speaking publicly about 10 days before a meeting (the 'quiet period')."
9. **Step 3 (The committee)** — the 5-color Dovish→Hawkish legend — The swatches have no labels, so I had to work out from the seats that grey = hold and yellow = raise 1/4. I still don't know what the blue and orange swatches mean. — Label each swatch with its move (cut 1/2, cut 1/4, hold, raise 1/4, raise 1/2).
10. **Step 3 (The committee)** — Barr panel: "…act decisively if it is not speech:barr:2026-09-01:barr20260901a-htm." — A raw code sits in the middle of the sentence. The cited source is titled "Unlocking Opportunities for Workers and Entrepreneurs with a Criminal Record", which doesn't seem to be about inflation at all, so I wondered whether the citation was wrong. — Turn codes into short footnote links, and say what the source actually supports.
11. **Step 3 (The committee)** — "Simulated dissent odds: 22% against Hold" (Barr, who prefers a raise) and "5% against Hold" (Warsh, who prefers Hold) — I didn't understand what "dissent odds" means for someone who prefers the proposal. I also didn't understand why someone who wants a raise is only 22% likely to vote against a hold. — Add one sentence: "Members often prefer one move but still vote yes; dissent odds = chance they vote no."
12. **Step 3 (The committee)** — Warsh: "We raised rates six weeks ago… I take that seriously: we still have work to do." with preference "Hold" — First-person text reads like a real quote. "We still have work to do" sounded like he wanted a raise, yet his preference is hold. — Add an "(AI-written)" marker on first-person text, and give one line that links the reasoning to the preference.
13. **Step 3 (The committee)** — "SIMULATED VIEW OF THE SIMULATED BARR" — "Simulated" twice in one label felt clumsy and made me reread it. — "Simulated Barr's view".
14. **Step 4 (The Chair's proposal)** — "MAJORITY RULE (D33, OFFICIAL)" / "BROADEST-SUPPORT RULE (D32, OLD, FOR COMPARISON)… Would have proposed: Raise 1/4 point" — I don't know what D32/D33 are. I also don't understand how a rule backed by only 4 of 12 could be "broadest support". — Drop the D-numbers and explain the old rule in one line, or hide it.
15. **Step 5 (The vote)** — "Seats tagged '2nd call' were asked again because their simulated voting rule was unclear" — "Voting rule" was never introduced. — Define it ("each member's own if-then rule for when they dissent").
16. **Step 5 (The vote)** — after "Show actual vote", the YES/ACTUAL tag boxes overlap the seat circles and each other (Paulson, Bowman, Cook). The "How to read it" box talks about "a green ring… and a red ring", but what I saw were small tag boxes. The button still read "Show actual vote" after I clicked it. — Fix the overlap, match the wording to the visuals, and toggle the label to "Hide actual vote".
17. **Step 5 (The vote)** — Cook: simulated prefers Hold, actually dissented — From this screen I couldn't tell which way Cook dissented (for a cut or a raise). I only learned it was for a raise from the actual statement in Step 6. — Show the dissent direction in the actual row ("dissent → wanted raise").
18. **Step 5 (The vote), September** — the seat order around the table changes between meetings (Logan is top-left in September, bottom-left in October) — I briefly thought I was looking at different people. — Keep seats in a fixed order across meetings.
19. **Step 5 (The vote), September** — 6 members preferred a hold, yet all 12 voted yes on a raise — This is the same "prefer vs. vote" puzzle as point 11, and it is never explained. — Say "members usually vote with the Chair even when they'd prefer otherwise; only a dissent shows disagreement."
20. **Step 6 (The statement)** — "The simulated statement changed 3 sentences; the Fed changed 4." — I counted 4 changed spots in the simulated version (the vote count, the decision sentence, "Today's", and the new dissent sentence). — Say what counts as a "sentence changed" (e.g. "not counting the vote line").
21. **Step 6 (The statement)** — "dual mandate", "ample reserves", "federal funds rate" — None of these are tap-to-define, but they are the core of the statement. — Make them tappable.
22. **Step 6 (The statement)** — "The statement writer" — Is it another AI agent, or a person? — "an AI statement writer".
23. **Step 7 (How it scored)** — "the last row checks the dot plot" — There is no dot-plot row on this screen; the last row is statement similarity. — Remove the sentence when there is no SEP, or add the row.
24. **Step 7 (How it scored)** — "three simple baselines: market pricing, copying the last statement, and everyone voting with the majority" — The screen also shows "No change", "Last dissenters again" and "Repeat baseline", which is more than three, with different names. "Last dissenters again" vs "Repeat baseline" looked like the same thing with two names. — List every baseline once, with one name each.
25. **Step 7 (How it scored)** — "Dissent odds error (Brier…): 0.134 / 0.139 / 0.141" — Even with the definition, I couldn't tell whether 0.005 is a meaningful win. "Statement similarity 0.883" — similarity measured how? — Add "small difference" context and a one-line description of the similarity score.
26. **Step 8 (Overview)** — "stored round: model 21 vs majority 22 of 24" and "In the fresh runs the model ties it (22 vs 22 of 24)" — I don't know what "stored round" vs "fresh runs" means, or which result is the real one. — Explain once ("we ran each meeting twice…"), or show only one.
27. **Step 8 (Overview)** — "RATE PROJECTIONS (DOTS) … closer on 2 of 4 horizons … 12 voters of 18 participants" — Dots were never shown in the walkthrough, and "horizons" and "voters vs. participants" are new ideas here. — Add a sentence: "only 12 of the 18 officials vote, but all 18 submit forecasts."
28. **Step 8 (Overview)** — "HEADLINE PREDICTION · DECEMBER 9 … pending. Predictions are committed before the 2 p.m. ET announcement" — I couldn't tell whether a December prediction already exists or hasn't been made yet, and why it is the "headline" when the page walks through October. — Say "Prediction not yet made / sealed on <date>".
29. **Step 8 (Overview)** — "What's built: 14 Claude skills… 6 data pipeline scripts… 41 recorded design decisions" — This means nothing to a reader of results. "Claude skills" is unexplained. — Move it lower or drop it.
30. **Step 8 (Overview), meeting switcher** — after I switched to September on the Overview, nothing visibly changed except "· September 16, 2026" in one Explore item. The key finding still talks about October. — Either hide the switcher on the Overview or say "this page covers both meetings".
31. **Explore further → Simulated members' full reasoning** — the Logan go-round is packed with codes (econ:PCEPI, speech:logan:2026-10-01:lkl261001) and jargon ("go-round", "headline vs. core PCE", "term premiums", "restrictive", "offsides", "risk-management cuts", "guidance dissent"). — Collapse codes into numbered footnotes; define go-round and PCE.
32. **Explore further → Simulated members' full reasoning** — the Logan text says she would dissent "As in July", but the vote screen showed her real vote as yes. It was only the Limits section that explained why her profile predicted a dissent that didn't happen. — Link to that Limits note from her row.
33. **Explore further → Sources** — speech titles like "Trimming the Sails…" have no speaker name. — Add who gave each speech.
34. **Explore further → Dot plot (October)** — "No Summary of Economic Projections at this meeting" — "Summary of Economic Projections" is not defined, and I didn't know why only some meetings have one. — Define it and say it comes out 4 times a year.
35. **Explore further → All backtests** — column headers "MARKET (D2)", "POOLED (D35)", "15 Hold vs 9 +25", "83% on actual · stale", "MEMORIZATION PROBE: does not appear to know" — These are almost all unexplained. 15 vs 9 adds up to 24 votes from 12 members, which I couldn't explain. — Plain-language headers, plus one line each on "pooled", "stale" and "memorization".
36. **Explore further → Limits** — "profiles are written with November 2026 knowledge" — This sounds like the AI knew the answers, which undermines the whole test. The reassurance that follows ("built only from evidence dated before…") is dense. — Lead with the reassurance in plain words.

#### Terms I needed to look up
- target range (tapped)
- basis points (tapped)
- market pricing (tapped)
- cutoff (tapped)
- Brier score (tapped)
- dot plot (tapped)
- dovish / hawkish (I checked the definition)
- futures / CME FedWatch (not defined)
- quiet period (not defined)
- federal funds rate, dual mandate, ample reserves (not defined)
- PCE / core vs. headline inflation, CPI (not defined)
- term premiums, "restrictive" policy (not defined)
- Summary of Economic Projections (not defined)
- go-round, voting rule, second call (not defined)
- baseline (tappable on the Overview; the meaning was mostly clear from context)

#### What worked well
- The intro is clear about what the project is and why it's interesting, in two short paragraphs.
- The 8-step progress bar and the one-sentence headline on each step: I always knew where I was and what the takeaway was.
- The SIMULATED vs. ACTUAL tags, and the "Simulation — not statements by Federal Reserve officials" banner, made real vs. AI clear almost everywhere.
- The "What you're looking at" note on each step.
- Step 4's bar with a "majority" line made the proposal logic easy to see.
- Step 6's strike-through/highlight edits, with a toggle to the Fed's real edits, were very intuitive.
- Step 7's honest headline ("Right on the decision, but so was the market") built trust.
- The key finding ("Speeches reveal what members want, but not when they'll dissent") is a clear, memorable takeaway.
