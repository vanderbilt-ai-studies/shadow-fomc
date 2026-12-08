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
| results/2026-12-09-early/run-1 | barr | yes |  |
| results/2026-12-09-early/run-1 | bowman | no | the November "more attentive to inflation" and "work remained" claims aren't in any quote she cited |
| results/2026-12-09-early/run-1 | waller | yes |  |
| results/2026-12-09-early/run-2 | cook | yes | small overreach, since nothing she cited backs a "steady, incremental" preference, but the +1/4 itself follows from her October dissent |
| results/2026-12-09-early/run-2 | jefferson | yes | the size is inferred, but "stronger reaction only if unanchored" supports a gradual step |
| results/2026-12-09-early/run-2 | williams | yes |  |

Marked by the owner 2026-11-30, in chat, from each member's preferred move, its reasons, and its most
relevant cited quotes (the agent had checked the cited numbers against the data). Owner's reply, word for word:
> 1 yes, 2 no: the November "more attentive to inflation" and "work remained" claims aren't in any quote she cited, 3 yes, 4 yes: small overreach, since nothing she cited backs a "steady, incremental" preference, but the +1/4 itself follows from her October dissent, 5 yes: the size is inferred, but "stronger reaction only if unanchored" supports a gradual step, 6 yes

**Agent error in the material shown (found 2026-11-30, after the owner's marks):** for Bowman (run 1) the agent
showed five of her 13 cited quotes, chosen by word overlap with her claim, and added a note that none of them
said "more attentive to inflation" or "work remained". That note was wrong: her cited Nov 10 speech
(`speech:bowman:2026-11-10:…`, packet lines 332 and 334) says "with the labor market improving since last year, I
am more attentive to the inflation side of our mandate" and "there is still work to do to bring inflation closer
to 2 percent". The AI grader had these lines and called both claims backed. The owner's "no" for Bowman was
made on incomplete material; it is kept as given, and the owner was asked whether to re-mark it and replied "probably leave it", so the "no" stands. Fix for the
final runs: show the owner every cited quote, not a selection.

**Agreement so far:** 5 of 6 (all but Bowman, where the disagreement came from the agent's incomplete material).

## Final December runs (E8 standard applies)

Members picked Dec 8 by `grade_reasoning.py sample` (seeded). The material shown to the owner, with **every** quote each member cited, is in [e8-final-material.md](e8-final-material.md).

| Run | Member | Consistent? (yes/no) | Owner's note |
| --- | --- | --- | --- |
| results/2026-12-09-final/run-1 | jefferson |  |  |
| results/2026-12-09-final/run-1 | warsh |  |  |
| results/2026-12-09-final/run-1 | williams |  |  |
| results/2026-12-09-final/run-2 | cook |  |  |
| results/2026-12-09-final/run-2 | paulson |  |  |
| results/2026-12-09-final/run-2 | waller |  |  |
| results/2026-12-09-final/run-3 | hammack |  |  |
| results/2026-12-09-final/run-3 | logan |  |  |
| results/2026-12-09-final/run-3 | warsh |  |  |

Model grader status (attempt 1, batches of 6): run 1 caught 3 of 4 planted mismatches (**not trusted**, grades kept, not counted toward E8); runs 2 and 3 caught 4 of 4 (trusted). **Run 1 attempt 2** (owner, Dec 8: "Re-grade run 1"): again 3 of 4, **not trusted**; it missed the same planted case (Powell's policy claim paired with Waller's evidence, graded "partly" both times). The planted cases are seeded by the run path, so both attempts got the same ones; that claim also cites the minutes and core PCE, which are not member-specific, so the swap leaves some genuine support. Both attempts are kept and do not count toward E8.

**After D49** (#24, owner: "Approve D49"; planted cases now carry only the other member's own speeches): all three runs re-graded (run 1 attempt 3, runs 2 and 3 attempt 2). Planted mismatches caught **4/4 in every run (trusted)**; members consistent **12/12 in every run**. **These are the attempts that count toward E8.** Run-to-run noise: between attempts some members' verdicts moved between "supported" and "partly" (run 1: 5 members, run 2: 7, run 3: 3), never to unsupported. Verdicts stay out of this sheet until the owner has marked.

## Agreement

Filled in from `grade_reasoning.py agree` once the marks above are in. Six members is a small sample:
report the count, not just the rate.
