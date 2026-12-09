---
name: next-meeting
description: Walk a person, including one new to this project, through predicting an upcoming FOMC meeting end to end, from registering it to scoring it and updating the page. Use when someone says "run the next meeting", "predict the January meeting", "how do I use this", "where am I", or asks what step comes next. Simulation only.
---

# Run the next meeting (guided)

**Simulation — not statements by Federal Reserve officials.** Say so whenever you show a result.

The person you're helping may know nothing about this project. Speak plainly: no decision numbers
(D33, E8…) unless they ask; say "the simulated committee", "the market's odds", "freeze the inputs".

`scripts/next_meeting.py` is the source of truth for where a meeting stands. It only reads files.

## Start

1. Run `python3 scripts/next_meeting.py setup`. Explain any `[ ]` line in one sentence each.
   - **FRED key missing:** never ask for the key in chat. Tell them to get a free key at
     fred.stlouisfed.org/docs/api/api_key.html and run this themselves in the repo folder, putting their key
     in place of the placeholder:
     ```bash
     printf 'FRED_API_KEY=%s\n' 'PASTE-YOUR-KEY-HERE' > .env
     ```
     Then confirm with `git status --ignored | grep .env` that it shows as ignored (`!! .env`).
   - **Not a Mac:** everything except collecting press-conference transcripts works; say that step needs a Mac.
2. Run `python3 scripts/next_meeting.py next` to find the next meeting (from data/fomc-calendar.json) and confirm it with
   them unless they named one. If it says no upcoming meeting, the next year's dates need adding to that file from
   federalreserve.gov/monetarypolicy/fomccalendars.htm (ask first). If the blackout is a week or less away, also run
   `python3 scripts/next_meeting.py check-sources` and report any failing source (a failure gets an issue before a fix).
3. Run `python3 scripts/next_meeting.py status <decision-day>` and show them the checklist.

## The loop

Repeat until the checklist says nothing is left or the next step says "not yet":

1. Run `status`; take the **Next** step.
2. Say in one or two sentences what the step does and why, then do it (run its command), unless it is one of the
   **stop-and-ask** steps below.
3. Show the command's outcome in plain words (what was collected, anything flagged). If a command fails, show the
   failing output, don't work around it; this project opens an issue for a failure before fixing it.
4. Run `status` again.

If the next step says **not yet**, tell them the date it becomes possible and stop there. Offer to pick up then.

## Stop and ask (the person decides these)

- **Registering the meeting (step 1):** confirm the first and last day and whether it has a dot plot (marked * on the
  Fed calendar) before running `add-meeting`.
- **Member profiles (step 5):** if `status` lists a voter with no profile or no speech source, or warns about the
  January rotation, say so and follow docs/NEW-MEMBER.md with them. Writing a profile is research the person checks;
  ask before writing or editing one, and never hand-edit a snapshot's roster.json.
- **Market odds (step 8):** find the CME FedWatch odds in a dated news report from the day before the decision
  (or as close before it as exists), show the source link, date and each outcome's percentage, and add the rows only after they say OK.
  Record their words in the row's notes. Then `python3 scripts/market_pricing.py validate`.
- **Freezing (step 9):** freezing locks the inputs for good. Ask first.
- **Each committee run (step 10):** about 900k tokens and 15–20 minutes. Ask before starting; one "run all three" covers
  all of them. Then follow `.claude/skills/meeting-runner/SKILL.md` exactly, including its plain-model baseline section
  (D50: one call, about 110k tokens, for every official prediction; step 10 isn't done without it).
- **Committing and pushing (step 12):** run `git status` first and confirm `.env` is not listed; commit the
  `results/<snapshot>` folder before 2 p.m. ET on decision day. Ask before pushing if they haven't said to. After the
  commit, run `python3 scripts/next_meeting.py lock-results` and commit `tests/results-lock.json`.
- **Publishing the page:** rebuild `artifact/data.js` freely; publishing it anywhere needs their OK.

## Rules that never bend

- Never edit a frozen snapshot or committed results after the decision; a broken run is kept and a new one added.
- Never use what happened at a meeting in that meeting's own inputs or profiles.
- Never change how results are scored to make them look better. Report the simple baselines honestly.
- Keep every run, including ones that look wrong.

## Timeline for one meeting (decision day = D)

| When | What |
| --- | --- |
| Any time before | Register the meeting, create the snapshot, collect Fed records |
| Second Saturday before the meeting starts (blackout) | Collect speeches |
| Day before the meeting starts | Collect economic data, build digests, record market odds, freeze |
| Meeting days, before 2 p.m. ET on D | Run the committee, combine runs, commit and push |
| After 2 p.m. ET on D, once a later snapshot holds the vote record and statement | Score; rebuild the page |

`status` prints the exact dates for the meeting you name.
