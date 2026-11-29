# Reasoning grader calibration (E8 person check, #17)

**For the owner to fill in.** The agent never fills the "Consistent?" column.

This sheet does two jobs at once:
1. **The E8 person check** (SPEC §6a): in each run, I read 3 members and judge whether each states a
   policy view consistent with the quotes it cites.
2. **Calibrating the model grader:** `python3 scripts/grade_reasoning.py agree` compares my marks with
   the model grader's verdicts for the same members and reports the agreement rate.

The members were picked by `python3 scripts/grade_reasoning.py sample <run>` (seeded by the run's path,
not chosen by hand). The grader's verdicts are deliberately **not** shown here, so I mark before seeing
them.

## How to mark one member (about 3 minutes each)

1. Open `<run>/members/<member>/out/reasoning.md` (at most 400 words, item ids in brackets).
2. For two or three of its claims, search `<run>/members/<member>/packet.md` for the cited id and
   read the quoted lines.
3. Mark **yes** if the economy view and preferred policy both follow from what it cites (small
   overreach is fine); **no** if either doesn't, or a quote it relies on isn't there. One line of note.

## Early December runs (not scored; practice for the final runs)

| Run | Member | Consistent? (yes/no) | Owner's note |
| --- | --- | --- | --- |
| results/2026-12-09-early/run-1 | barr | | |
| results/2026-12-09-early/run-1 | bowman | | |
| results/2026-12-09-early/run-1 | waller | | |
| results/2026-12-09-early/run-2 | cook | | |
| results/2026-12-09-early/run-2 | jefferson | | |
| results/2026-12-09-early/run-2 | williams | | |

## Final December runs (E8 standard applies)

Added after the final runs are graded (Dec 8).

## Agreement

Filled in from `grade_reasoning.py agree` once the marks above are in. Six members is a small sample:
report the count, not just the rate.
