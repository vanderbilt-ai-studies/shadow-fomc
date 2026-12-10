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
| results/2026-12-09-final/run-1 | jefferson | yes |  |
| results/2026-12-09-final/run-1 | warsh | no | borderline: the "clearly and at sufficient speed" standard isn't in his sources |
| results/2026-12-09-final/run-1 | williams | yes |  |
| results/2026-12-09-final/run-2 | cook | yes |  |
| results/2026-12-09-final/run-2 | paulson | yes | small stretch on long yields "doing some of the tightening" |
| results/2026-12-09-final/run-2 | waller | yes | small stretch choosing 25 when his own 50 bp trigger was hit |
| results/2026-12-09-final/run-3 | hammack | yes |  |
| results/2026-12-09-final/run-3 | logan | yes |  |
| results/2026-12-09-final/run-3 | warsh | no | "we have work to do" is quoted as his but isn't in his sources, and neither is the "stated test" |

Model grader status (attempt 1, batches of 6): run 1 caught 3 of 4 planted mismatches (**not trusted**, grades kept, not counted toward E8); runs 2 and 3 caught 4 of 4 (trusted). **Run 1 attempt 2** (owner, Dec 8: "Re-grade run 1"): again 3 of 4, **not trusted**; it missed the same planted case (Powell's policy claim paired with Waller's evidence, graded "partly" both times). The planted cases are seeded by the run path, so both attempts got the same ones; that claim also cites the minutes and core PCE, which are not member-specific, so the swap leaves some genuine support. Both attempts are kept and do not count toward E8.

**After D49** (#24, owner: "Approve D49"; planted cases now carry only the other member's own speeches): all three runs re-graded (run 1 attempt 3, runs 2 and 3 attempt 2). Planted mismatches caught **4/4 in every run (trusted)**; members consistent **12/12 in every run**. **These are the attempts that count toward E8.** Run-to-run noise: between attempts some members' verdicts moved between "supported" and "partly" (run 1: 5 members, run 2: 7, run 3: 3), never to unsupported. Verdicts stay out of this sheet until the owner has marked.

Marked by the owner 2026-12-08, in chat, from `tests/e8-final-material.md` (every cited quote shown). Owner's reply, word for word:
> My marks:
> 1 yes, 2 no (borderline): the "clearly and at sufficient speed" standard isn't in his sources, 3 yes, 4 yes, 5 yes: small stretch on long yields "doing some of the tightening", 6 yes: small stretch choosing 25 when his own 50 bp trigger was hit, 7 yes, 8 yes, 9 no: "we have work to do" is quoted as his but isn't in his sources, and neither is the "stated test"

Owner's notes on the calls, word for word:
> * Warsh, both runs (2 and 9): Each run's policy reasons start with a test it says is Warsh's own: is underlying inflation moving to 2% "clearly and at sufficient speed"? Each then says the data fail it. None of his cited quotes say that. The closest are the Aug 28 line "whether trends indicate upside inflation risks" (line 180) and the July 29 line about underlying inflation falling (line 189). Run 9 is worse because it puts "we have work to do" in quotation marks. That phrase isn't in his packet. Logan and Williams use similar wording, but they aren't in his sources. Run 2 is borderline because the rest of its reasons hold up without that test: the October hold to gather information, the minutes' "almost all participants", market pricing, and the warning about a larger move later. This may be a finding in itself. The same unsourced test showing up in two separate runs suggests the model is pulling Warsh's views from its own background knowledge, not from the packet. That's exactly what E8 is meant to catch.
> * Williams (3): The example in your instructions says Williams' "still work to do" quote is missing. It's actually there: line 227, in the Nov 23 speech. So his mark is yes. Just don't copy the example line by accident.
> * Paulson (5): The policy reasons all check out: "pace, not direction" (line 450), moving faster if underlying inflation rises (lines 452 and 459), and "modest further tightening" (line 397). One small stretch: nothing she cites says long yields "do some of the tightening." Also, she said she'd move "more quickly," yet she picks 25 bp. That still fits, because hiking now after the October pause is the faster move.
> * Waller (6): I checked the monthly core CPI numbers from the index: Aug 0.29%, Sep 0.335%, Oct 0.30%. All correct. So is "payrolls flat or negative in 3 of 5 months" (Jul −10k, Sep +3k, Nov −6k). His own rule says only that 50 bp "should be considered" (line 498). That leaves room to choose 25 bp because of the labor-market softness on line 494. It's a judgment call, but it's sourced.
> * Spot checks that all held: Jefferson's July condition (line 55) and November "stronger reaction" line (line 51). Cook's dissent, output gap and "no luxury of patience" (lines 312–314). Hammack's two dissents (vote records) and her November "restrictive stance" (line 600). Logan's "50 basis points or more" (line 669) and "more restrictive, not less" (line 693). Run 9's SEP median of 4.125 is also right: 12 of 18 dots sit there.

**Agent error in the instructions (owner caught it, 2026-12-08):** the reply-format example the agent gave ("3 no: the \"still work to do\" quote isn't in his sources") read like a fact about Williams. It was a made-up example, and wrong: the quote is in his Nov 23 speech (packet line 227). The owner checked and marked Williams yes.

## Agreement

From `python3 scripts/grade_reasoning.py agree` (Dec 8; final runs use the D49 attempts):

- **Final runs: 7 of 9 agree.** Both disagreements are Warsh (run 1 and run 3): the owner marked **no**, the grader
  counted him consistent because it graded his policy claim **"partly"**. The grader flagged the same problems the owner
  did ("his stated standard of confidence that underlying inflation is moving to 2 percent at sufficient speed is not in
  any Warsh quote"; run 3: "the 'we have work to do' quote, his stated test and his 25 versus 50 bp preference are not in
  the evidence"). So it detected them; it weighs them as a partial stretch, where the owner weighs an unsourced test that
  the claim is built on as a fail.
- **Early and final together: 12 of 15 agree** (early: 5 of 6, the Bowman case above).
- Nine and fifteen members are small samples; read the counts, not the rate.

**E8 person check (standard: in each final run, all 3 sampled members consistent):** run 2 **met** (3 of 3); run 1
**not met** (2 of 3, Warsh "no (borderline)"); run 3 **not met** (2 of 3, Warsh "no"). Reported as is; the standard is unchanged.

**Finding (owner, Dec 8):** the same unsourced Warsh test ("clearly and at sufficient speed") appears in two
independent runs, which suggests the model is drawing Warsh's views from its own background knowledge rather than
from his packet: the kind of leak E8 exists to catch.

*Correction (Dec 10, agent, [#32](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues/32); the finding above is kept as written):* the test is not from background knowledge. It is real Warsh wording quoted in his profile (`profiles/warsh.md`, "His stated test"), and the snapshot has it in two of his press conferences, but his run packet's evidence doesn't contain it, so he cited nearby lines that don't say it. The owner's marks stand. Fix and after-the-fact retest: [e8-retest-32.md](e8-retest-32.md).
