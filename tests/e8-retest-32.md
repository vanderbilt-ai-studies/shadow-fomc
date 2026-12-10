# E8 retest after the #32 fix: the simulated Warsh (after the fact)

*Simulation — not statements by Federal Reserve officials.* Issue: [#32](https://github.com/vanderbilt-ai-studies/shadow-fomc/issues/32).
This is a labeled, after-the-fact retest. It does **not** count for December: the December runs, their E8 result
(not met) and the verdict stay as they are.

## What failed (before)

E8 standard (SPEC §6a): each view must follow from the quotes it cites, judged by the owner reading every cited line.
In December's final runs the owner marked the simulated Warsh **no** in run 1 (borderline) and run 3 (run 2's draw
didn't include Warsh). Owner's note, word for word: "Each run's policy reasons start with a test it says is Warsh's own:
is underlying inflation moving to 2% "clearly and at sufficient speed"? Each then says the data fail it. None of his cited
quotes say that." ([calibration sheet](reasoning-grader-calibration.md))

**Diagnosis (corrected Dec 10, on #32):** the test is real Warsh wording, quoted in his profile
(`profiles/warsh.md`, "His stated test"), but his run packet's evidence doesn't contain that line. Profile ids are
background only (member rule 3), so the member attached nearby lines that don't say it. The first explanation, that
the model drew on its own background knowledge, was wrong.

## What changed (commit 4673cd4)

- **Member rule 7:** wording or a test taken from the profile must cite an evidence line that says it, or be labeled as
  coming from the profile. It is the only change to the packet: the retest packets equal December's Warsh packet
  plus those 4 lines (checked with `diff`; December's three Warsh packets are byte-identical).
- **`scripts/check_profile_wording.py`:** flags 5-word runs an output shares with a quotation in its profile but not
  with its packet's evidence, as labeled or unlabeled. It is outside the scorer lock and changes no score.

## Same inputs, same model, three calls (after)

Frozen snapshot `2026-12-09-final` (hash `acc5ec15…`, verified), same model (`claude-opus-5-5`), three independent calls,
as there were three final runs. Records: `results/2026-12-09-final/retest-32-warsh/call-<n>/retest.json`.

| | December run 1 | December run 2 | December run 3 | Retest call 1 | Retest call 2 | Retest call 3 |
| --- | --- | --- | --- | --- | --- | --- |
| Preferred move, vote | +25, yes | +25, yes | +25, yes | +25, yes | +25, yes | +25, yes |
| Profile wording presented as cited (check, unlabeled) | 2 | 2 | 3 | **0** | **0** | **0** |
| Profile wording labeled "per the profile" | 0 | 0 | 0 | 2 | 3 | 3 |
| Member-output check (citations resolve, format) | ok | ok | ok | ok | ok | ok |
| Owner's E8 mark | **no** (borderline) | not drawn | **no** | **yes** | **yes** | **yes** (small stretch on long yields) |
| Tokens | 68,263 (Warsh) | | | 67,837 | 67,812 | 68,232 |

The fix changes how the view is attributed, not the decision: all six calls prefer +25 and vote yes.

## Owner's read (the E8 criterion)

Material, with every cited line and nothing left out: [e8-retest-material.md](e8-retest-material.md).

Marked by the owner 2026-12-10, in chat, from that material. Owner's reply, word for word:
> 1 yes, 2 yes, 3 yes: small stretch on long yields.

**Result:** against the same E8 criterion and grader, the simulated Warsh went from **no** in both December runs the
owner read to **yes** in all three retest calls. The failure mode is fixed for Warsh on these inputs; December's E8
result (not met) stands, because the fix came after the fact.

## Limits

- After the fact, on a meeting whose outcome is known (the member reads only the frozen packet, which has no outcome).
- Warsh only, and only the attribution failure. Other members' flags from the check (short, generic phrases such as
  "rate by 25 basis points") were not retested and look like false positives of a 5-word match.
- The check catches profile *wording*; a paraphrased profile claim with wrong citations would pass it, so the owner's
  read stays the deciding grader.
