# Peer trial (E9, AC9, #21)

**For the owner to fill in.** One person who doesn't follow the Fed opens the page unaided.

**Standard (SPEC §6a, E9):** within 5 minutes, unaided, they state (1) the December prediction,
(2) the actual decision, and (3) whether it beat the market and no-change baselines.

## Setup
- Run after the December page is republished (Dec 10–11), so all three answers are on the page.
- Give them the link and say only: "Take five minutes with this page, then I'll ask three questions."
- Don't help or point. Start a timer.

## Record

Trial 1, recorded from the owner's message on Dec 9, 2026. The owner's notes are kept apart from the reader's words,
as the owner wrote them.

| Field | Entry |
| --- | --- |
| Date | Dec 9, 2026 (evening, after the page was republished with the December result) |
| Reader (first name or "a classmate"; no other personal details) | Matt |
| Follows the Fed? | No ("Doesn't follow the fed") |
| Device (phone / laptop) | Laptop |
| Time used | About 15 minutes ("spent around 15 minutes on it") |
| (1) December prediction, in their words | "It predicted that the fed would raise rates with a 12-0 vote." Right on direction and vote; the size (1/4 point) wasn't stated |
| (2) Actual decision, in their words | "the fed decided exactly that." Right |
| (3) Beat the market? Beat no change? In their words | "yes the prediction tied it so both were right and it didnt beat it, but the prediction had a better prediction of the statement rather than just copying last months." (Relayed by the owner after the trial, Dec 9.) Right on the market; "no change" not mentioned |
| Pass (all three right within 5 minutes)? | No: about 15 minutes against the 5-minute standard; the answers were right on the prediction, the decision and the market |
| Where they got stuck or misread something | "sometimes seemed a little geared more towards people will prior knowledge on the topic which is totally fine." Owner's note: "i couldnt scroll down far enough to see the bottom line because the bar at the bottom was blocking it" |
| One change they'd suggest | None given; "thought it was overall really good." |

## Trial 2

Recorded from the owner's answers on Dec 9, 2026 ("Matt again"; time "15"; "they are the same answers as before").
The reader had already seen the page and heard the three questions in trial 1, so this is not a fresh reader.

| Field | Entry |
| --- | --- |
| Date | Dec 9, 2026 (evening, after the bottom-bar fix, #29) |
| Reader (first name or "a classmate"; no other personal details) | Matt (same reader as trial 1) |
| Follows the Fed? | No |
| Device (phone / laptop) | Laptop |
| Time used | About 15 minutes |
| (1) December prediction, in their words | Same as trial 1: "It predicted that the fed would raise rates with a 12-0 vote." |
| (2) Actual decision, in their words | Same as trial 1: "the fed decided exactly that." |
| (3) Beat the market? Beat no change? In their words | Same as trial 1: "yes the prediction tied it so both were right and it didnt beat it, but the prediction had a better prediction of the statement rather than just copying last months." Right on the market; "no change" not mentioned |
| Pass (all three right within 5 minutes)? | No: about 15 minutes against the 5-minute standard; same reader as trial 1, so not unaided by prior exposure |
| Where they got stuck or misread something | Not reported separately |
| One change they'd suggest | Not reported separately |

## Trial 3

Recorded from the owner's message on Dec 9, 2026 ("mason just did it at the same time, spent 4:30 minutes"). Run at the
same time as trial 2. A new reader who had not seen the page before.

| Field | Entry |
| --- | --- |
| Date | Dec 9, 2026 (evening, after the bottom-bar fix, #29) |
| Reader (first name or "a classmate"; no other personal details) | Mason |
| Follows the Fed? | No ("doesn't follow the fed") |
| Device (phone / laptop) | Laptop |
| Time used | 4 minutes 30 seconds ("spent 4:30 minutes") |
| (1) December prediction, in their words | "the model predicted that the fed would raise rates with a voting score of 12 to 0." Right on direction and vote; the size (1/4 point) wasn't stated |
| (2) Actual decision, in their words | "The model predicted it correctly." Right, by implication: the Fed did what was predicted |
| (3) Beat the market? Beat no change? In their words | "It didn't beat it, it tied. Predicted statement also beat out just reusing last month's." On "no change", the owner, asked afterwards: "yeah wait sorry he said that too so it should pass" (his exact words on it weren't relayed). Right on the market and on "no change" |
| Pass (all three right within 5 minutes)? | Yes: 4:30, all three answered right, by the owner's call ("so it should pass"); run at the same time as trial 2 |
| Where they got stuck or misread something | Not reported |
| One change they'd suggest | Not reported |

## What I changed afterwards
(Each change gets its own issue with a before and after screenshot.)

## Practice run (Dec 5, 2026): simulated reader, does not count for E9

**Who:** a fresh-context AI agent (Sonnet) told to play a non-economics sophomore with no outside
knowledge of the Fed. It isn't a person and can't stand in for the official trial. It was run at the
owner's request ("pretend youre a different person with no prior knowledge").
**How:** every screen of the page was saved as text (all three meetings, every step, every collapsible
overview section, the glossary), with each clickable item pointing to the screen it opens. The reader
started on the screen that loads first and could open only what was clickable. It kept a 300-second
clock (about 250 words a minute when reading, faster when skimming, 3 s per click).
**Page state:** before the decision, so the right answers were (1) early prediction a 1/4-point rise,
(2) not decided yet, (3) not known for December.

| Field | Entry |
| --- | --- |
| Time used | about 221 s of 300 |
| Path | opening screen (October selected) → December button → overview → December "How it scored" → glossary ("baseline") |
| (1) December prediction | "raises the rate by a quarter point (to about 4-4.25%), everyone voting yes (12-0)", sure |
| (2) Actual decision | "I don't know. The page says it hasn't happened yet", sure |
| (3) Beat the baselines? | December too early; a right call would only match the market. Practice meetings: tied the market on the rate, tied the majority guess on votes, beat copy-last on the statement |
| Pass? | All three answered correctly for the page's state today (practice only) |

**Where it got stuck (its words, summarized):**
1. The first screen has October selected, but the text is about December, so it wasn't sure which
   meeting the page was about. It had to click December itself.
2. It wasn't sure whether "Start: walk through one meeting" or "Skip to the overview" was the quick way
   to the answers. It guessed the overview.
3. The overview is about 1,500 words. The answers are spread across the December box, the results cards and the
   timeline, and "not decided yet" appears only about halfway down.
4. A card labeled "Early prediction (official one comes from the final runs)" with a pending badge made it unsure whether the prediction counts.
5. "22 of 24 simulated member preferences" next to "vote 12-0" looked inconsistent.
6. It couldn't tell whether the badges ("ties best baseline", "ahead of baselines", "mixed") were good or bad.
7. December "How it scored": the baseline "Last meeting's dissenters dissent again: Hammack and Cook" read as a contradiction of "12-0, no dissents".
8. Words it didn't know: dissent, dots, similarity, precision/recall, parity, tokens, second calls, pooled.

**Its one suggested change:** a short box at the top of the first screen with the three answers
(the December prediction; "the Fed hasn't decided yet"; the practice results against the simple guesses),
and December selected by default instead of October.

**Outcome (owner: "Yes, fix both"):**
1. **Three labeled answers on the opening screen**, replacing the "So far" paragraph:
   "What does it predict for December?", "What did the Fed decide?", "Did it beat the simple guesses?".
   They're generated from the results. Before the decision they say the Fed hasn't announced yet. Afterwards they give the
   actual decision and whether the rate call beat, matched or lost to the market and "no change". Member names are never
   shown there. Tests: `test_opening_screen_gives_the_three_answers`, `test_opening_answers_after_the_decision`.
2. **December opens first once it's decided.** This was already the rule, but with both early and final runs the early ones
   would have opened, because "early" sorts first. Now the official final runs open first.
   Test: `test_decided_final_runs_open_first`.
Not changed: the overview's length, the 22-of-24 vs 12–0 wording, the badge words, and the
"last meeting's dissenters" baseline wording. The three answers now sit above all of these, so a reader
needn't reach them to answer the questions.
