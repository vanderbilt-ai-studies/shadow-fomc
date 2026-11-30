---
name: reasoning-grader
description: Grade whether each simulated member's economy view and preferred policy follow from the evidence it cites (E8 model grader, issue #17, D44). Use after a committee run is assembled, when the owner asks for the reasoning to be graded. Reads run outputs only; makes no committee calls.
---

# Reasoning grader (E8)

**Simulation — not statements by Federal Reserve officials.** The claims graded here are AI-written.

`scripts/grade_reasoning.py` does every deterministic step; you make the grader calls, each a separate
fresh-context subagent that reads one packet and writes its own `grades.json` (no transcribing, D27).

## Why it's built this way

- **Code** already checks that each citation resolves (AC3). **The owner** reads 3 members per final run
  (E8). The model grader covers the judgment in between for **every** member.
- **Only what the member saw:** each case shows the claim and the lines tagged with the ids it cites,
  from that member's own packet. The grader sees no outcome and uses no web.
- **Planted mismatches:** each batch carries cases where one member's claim is paired with another
  member's evidence. The key stays in `key.json`, which the grader never reads. A batch that misses one
  is reported as **not trusted**; its grades are kept but not counted toward E8.
- **A different model** from the one that wrote the members (`model: sonnet`), so the grader isn't
  grading its own writing.
- **Calibrated against the owner:** `tests/reasoning-grader-calibration.md` holds the owner's marks for
  the seeded sample; `grade_reasoning.py agree` reports how often they match. Report the rate with its
  count (it is a small sample).

## Steps (RUN = results/<snapshot>/run-<n>)

1. `python3 scripts/grade_reasoning.py prepare RUN --batch-size=6` → `results/<snapshot>/reasoning-grades/run-<n>/attempt-<a>/batch-<k>/packet.md`.
   Each prepare makes a new attempt; earlier attempts are kept. Batches of 6 halve the per-call overhead.
2. For each batch, start a subagent with `model: sonnet`: "Read this one file (in several Read calls if it is long):
   <packet>. Use no other files and no web. Follow its instructions exactly. The output folder is:
   <…/batch-k/out>". Run the batches in parallel; record each call's tokens.
3. `python3 scripts/grade_reasoning.py collect RUN` → `grades.json` and `grades.md` beside `key.json`.
4. `python3 scripts/grade_reasoning.py sample RUN` names the members for the owner's E8 read; add them to
   the calibration sheet with an empty mark. Never fill the owner's column.
   When showing a member to the owner, show **every** quote it cited, never a selection: a selection once
   left out the two lines a claim rested on and led to a wrong "no" (Bowman, Nov 30).
5. Once the owner has marked them: `python3 scripts/grade_reasoning.py agree`.

If a grader writes invalid JSON or skips a case, `collect` stops and names it. Re-run only that batch's
call once (two-attempt limit), and record that it was re-run.
