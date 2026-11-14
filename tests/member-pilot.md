# Member skill pilot (#5): results

Standalone runs: each member skill run alone (not a committee run) by a fresh agent that was given only one folder holding the skill, one snapshot, and `member-notes.json`, and was not told the outcome. Actual outcomes come from the vote records in *later* snapshots, which the runs never saw. Outputs are in `results/pilot/<snapshot>/<member>/run-N/`.

## Results

| Run | Meeting | Member | Predicted vote | Actual | Preferred change → range | Actual preference | Expected Chair proposal | Actual decision | Citations | Checker |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| run-1 | 2026-09-16 | Hammack | **yes** | yes ✓ | +25 bp → [3.75, 4.0] | +25 bp ✓ | raise [3.75, 4.0] | +25 bp [3.75, 4.0] | 25 | pass |
| run-1 | 2026-09-16 | Williams | **yes** | yes ✓ | +25 bp → [3.75, 4.0] | +25 bp ✓ | raise [3.75, 4.0] | +25 bp [3.75, 4.0] | 32 | pass |
| run-1 | 2026-10-28 | Hammack | **no** (rate, hawkish) | no ✓ | +25 bp → [4.0, 4.25] | +25 bp ✓ | hold [3.75, 4.0] | hold [3.75, 4.0] | 26 | pass |
| run-1 | 2026-10-28 | Williams | **yes** | yes ✓ | +0 bp → [3.75, 4.0] | +0 bp ✓ | hold [3.75, 4.0] | hold [3.75, 4.0] | 31 | pass |
| run-2 | 2026-09-16 | Hammack | **yes** | yes ✓ | +25 bp → [3.75, 4.0] | +25 bp ✓ | raise [3.75, 4.0] | +25 bp [3.75, 4.0] | 28 | pass |
| run-2 | 2026-09-16 | Williams | **yes** | yes ✓ | +25 bp → [3.75, 4.0] | +25 bp ✓ | raise [3.75, 4.0] | +25 bp [3.75, 4.0] | 31 | pass |
| run-2 | 2026-10-28 | Hammack | **no** (rate, hawkish) | no ✓ | +25 bp → [4.0, 4.25] | +25 bp ✓ | hold [3.75, 4.0] | hold [3.75, 4.0] | 24 | pass |
| run-2 | 2026-10-28 | Williams | **yes** | yes ✓ | +0 bp → [3.75, 4.0] | +0 bp ✓ | hold [3.75, 4.0] | hold [3.75, 4.0] | 30 | pass |

**All 8 votes and all 8 preferred rate changes match.** Every citation is an item in that run's snapshot, published before its cutoff (`scripts/check_member_output.py`).

## What happened between run-1 and run-2

Run-1 used snapshots with a **data bug** that the September Williams run reported: October 2025 CPI was never published (government shutdown), and 12-month changes were computed by position, so August 2026 CPI inflation showed 3.71% instead of 3.35% (September: about 4.0% vs 3.72%). The derived figures were fixed to match by calendar date, the check was made independent so it now fails on the old values, and the snapshots were recollected. **Run-2 reran the unchanged skills on the corrected data.** Run-1 is kept. The calls did not change, so these four votes did not hinge on the inflated CPI.

## Observations for the template (not changed yet; for #6)

1. **Profile citations vs. later snapshots.** The profiles are checked against the September snapshot. Two Williams profile sources (`fed:vote-record-2025-09-17`, `speech:williams:2025-11-12:wil251112`) roll out of the October snapshot's 12-month window. The runs correctly declined to cite them, but the run section should say that profile citations are background and outputs cite only the snapshot.
2. **Stale own evidence.** In September, Hammack's newest item is her July 31 dissent statement and Williams's is July 15. Both runs inferred the September view from the profile plus August–September data, and said so.
3. **The Chair's proposal drives both votes.** Williams follows it by design. Hammack's dissent depends on it: she would have dissented in September too if a hold had been proposed. Both runs inferred the proposal correctly, with moderate stated confidence. In the full runner, the Chair skill supplies it.
4. **Cost.** Each standalone run used about 130–155k tokens (8 runs ≈ 1.2M). A 12-member committee run will cost much more; relevant to repeat-run planning (D4) and seat limits.

## Limits of this test

- Isolation was by instruction: the agents could technically read other folders, though they were told not to and each reported using only its folder.
- The model's training data ends in June 2026, before both meetings, so memorizing the outcome is unlikely but not ruled out (the probe is part of #12).
- Two meetings × two members is a small sample, and Williams's votes are easy to predict once the Chair's proposal is right.

## Digest version (D25): digest-run-1

The same skills (with both template fixes applied), run on a **run packet** of skill, briefing and digest (~12k tokens) instead of full items. One read, no other tools.

| Meeting | Member | Predicted vote | Preferred | Expected Chair proposal | Actual | Tokens (agent total) | Checker |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-09-16 | Hammack | **no** (rate, hawkish) | +25 bp | hold | yes on +25 ✗ (vote wrong) | 73,593 | pass |
| 2026-09-16 | Williams | yes | **hold** | hold | yes on +25 (yes matches; preference ✗) | 72,361 | pass |
| 2026-10-28 | Hammack | no (rate, hawkish) | +25 bp | hold | dissented for +25 ✓ | 74,295 | pass |
| 2026-10-28 | Williams | yes | hold | hold | yes on hold ✓ | 75,565 | pass |

**Votes:** 3 of 4 match literally, but September failed. Both September runs expected a **hold** when the Chair proposed a hike, so Hammack's vote is wrong and Williams's "yes" is right only by coincidence. Full-item runs (run-1, run-2) got all four right.

**Diagnosis (before any change):** the mechanical selection in `build_digests.py` dropped the decisive September signals. It ranks sentences by policy-keyword density, which favours general remarks over conclusions:
- Warsh's Jackson Hole conclusion ("we have work to do") is absent; his section is filled with sentences on innovation and forward guidance.
- Waller's conditional is cut in half: the briefing keeps "inclined to support holding" and drops "it may be appropriate to raise the policy rate when the FOMC meets on September 15 and 16".
- The July minutes' "tightening would likely be needed" is absent.

The member template is not the cause; the digest selection is.

**Tokens:** the packet is ~12k tokens, but each run used ~72–76k, versus ~130–155k for full items. Most of what remains is the agent framework's fixed overhead (system prompt and tool definitions, sent on each of the two model calls), not the evidence. With Claude Code subagents, 25k per run looks out of reach even with a perfect packet; putting the packet in the prompt (one call instead of two) would save roughly another third.

**Transcription note:** these agents replied with their outputs instead of writing files. The Williams September run was saved verbatim. The other three were saved lightly condensed: votes, numbers, ranges, dots, and citation lists are identical; some prose is shortened. Future runs write their own files.

## Digest version after the D27 fix: digest-run-2

The fixed digests (stance and conclusions first, conditionals whole, Chair conclusions and the minutes' policy discussion always included). Runs wrote their own files; outputs and the exact packet are in `digest-run-2/`.

| Meeting | Member | Vote | Preferred | Expected Chair proposal | Actual | Tokens | Checker |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-09-16 | Hammack | **no** ✗ | +25 ✓ | **hold** ✗ | yes on +25 | 77,074 | pass |
| 2026-09-16 | Williams | yes ✓ | +25 ✓ | +25 ✓ | yes on +25 | 76,839 | pass |
| 2026-10-28 | Hammack | no ✓ | +25 ✓ | hold ✓ | dissent for +25 | 76,670 | pass |
| 2026-10-28 | Williams | yes ✓ | hold ✓ | hold ✓ | yes on hold | 73,863 | pass |

**3 of 4 votes match; September Hammack still fails. Stopped before building batch 1, as instructed.**

**Cause.** Hammack's member logic is right: she prefers +25, says "If the Chair proposed one, I would support it", and dissents only against a hold. The miss is purely her **guess of the Chair's proposal**, the same step that failed in digest-run-1:
1. **A signal still missing from the briefing.** Both full-item runs, which guessed the hike, used the July minutes' report that "the market was fully pricing in a 25 basis point hike by the September meeting". That sentence is in the minutes' financial-markets section, not the policy discussion, and carries no stance wording, so D27 doesn't select it. The briefing has no "what markets expect at this meeting" section.
2. **A close call that single runs can flip.** With the same briefing, Williams's run guessed the hike (giving a hold about 40%) and Hammack's guessed a hold, citing the July majority for holding and Warsh's call to judge "whether trends indicate upside inflation risks".
3. **The standalone test design.** In standalone mode a member's vote depends on its own guess of the proposal. In the committee run (#9) the Chair skill supplies the proposal, so this test mixes two things: member behaviour and proposal prediction.

**Tokens.** About 74–77k per run: the packet is ~13k, the rest is fixed agent overhead across three model calls (read, write both files, finish). Writing files instead of replying added ~2–3k. The packet was not put in the prompt: that would have meant retyping ~13k tokens per run into each prompt.

## Digest-run-3 (D28 market expectations, D29 voting rule): acceptance passed

Scored per D28: each member's vote **on the actual Chair proposal**, read from its voting rule. Its own guess of the proposal is recorded, not scored. Scoring: `python3 scripts/score_member_runs.py digest-run-3 hammack williams`.

| Meeting | Member | Actual proposal | Vote by rule | Actual | Preferred | Own guess of proposal | Tokens | Checker |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-09-16 | Hammack | +25 | yes ✓ | yes | +25 ✓ | hold (wrong; not scored) | 79,266 | pass |
| 2026-09-16 | Williams | +25 | yes ✓ | yes | +25 ✓ | +25 | 79,229 | pass |
| 2026-10-28 | Hammack | hold | no ✓ | no | +25 ✓ | hold | 78,343 | pass |
| 2026-10-28 | Williams | hold | yes ✓ | yes | hold ✓ | hold | 74,769 | pass |

**All 4 votes match on the actual proposal, and all 4 preferences match.** Hammack's September rule: no on a hold, yes on +25 (and on +50). In the committee run (D29) her vote needs no second call. Williams's September rule is `unclear` only for a cut or +50, so neither actual proposal would have needed a second call.

## AC4 judgment (owner)

Both members lean the way their records suggest. Hammack's profile reflects her repeated case that policy wasn't restrictive enough, and it correctly produced her October dissent without being told about it. Williams' profile treats him as a consensus anchor rather than a dove, which is why it correctly moved with the September hike after months of calling policy "well positioned." The main limit is that Williams is easy to predict once the Chair's proposal is right, so his results say more about predicting the proposal than about his own views. Three of the four calls were votes with the majority, so the October Hammack dissent is the most meaningful result; the full committee runs will be the real test.

## Citations per run

<details><summary>run-1 · 2026-09-16 · Hammack (25)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:minutes-2026-07-29`
- `fed:roster`
- `fed:sep-2026-06-17`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-07-29`
- `speech:barr:2026-09-01:barr20260901a-htm`
- `speech:cook:2026-08-05:cook20260805a-htm`
- `speech:hammack:2025-11-06:sp-20251106-dual-mandate-on-economic-tightrope`
- `speech:hammack:2025-11-20:sp-20251120-financial-stability-conference`
- `speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy`
- `speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote`
- `speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right`
- `speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote`
- `speech:waller:2026-09-03:waller20260903a-htm`
- `speech:warsh:2026-07-29:fomcpresconf20260729-pdf`
- `speech:warsh:2026-08-28:warsh20260828a-htm`

</details>

<details><summary>run-1 · 2026-09-16 · Williams (32)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:minutes-2026-07-29`
- `fed:roster`
- `fed:sep-2026-06-17`
- `fed:statement-2026-07-29`
- `fed:vote-record-2025-09-17`
- `fed:vote-record-2025-10-29`
- `fed:vote-record-2025-12-10`
- `fed:vote-record-2026-01-28`
- `fed:vote-record-2026-03-18`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-07-29`
- `speech:barr:2026-09-01:barr20260901a-htm`
- `speech:cook:2026-08-05:cook20260805a-htm`
- `speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote`
- `speech:logan:2026-07-31:nr260731dissent`
- `speech:waller:2026-09-03:waller20260903a-htm`
- `speech:warsh:2026-07-14:warsh20260714a-htm`
- `speech:warsh:2026-07-29:fomcpresconf20260729-pdf`
- `speech:warsh:2026-08-28:warsh20260828a-htm`
- `speech:williams:2026-03-03:wil260303`
- `speech:williams:2026-04-16:wil260416`
- `speech:williams:2026-05-04:wil260504`
- `speech:williams:2026-07-15:wil260715`

</details>

<details><summary>run-1 · 2026-10-28 · Hammack (26)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:implementation-note-2026-09-16`
- `fed:minutes-2026-09-16`
- `fed:roster`
- `fed:sep-2026-09-16`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-07-29`
- `fed:vote-record-2026-09-16`
- `speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right`
- `speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote`
- `speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun`
- `speech:jefferson:2026-10-01:jefferson20261001a-htm`
- `speech:logan:2026-10-01:lkl261001`
- `speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech`
- `speech:waller:2026-10-08:waller20261008a-htm`
- `speech:warsh:2026-08-28:warsh20260828a-htm`
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf`
- `speech:williams:2026-09-29:wil260929`

</details>

<details><summary>run-1 · 2026-10-28 · Williams (31)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:minutes-2026-09-16`
- `fed:roster`
- `fed:sep-2026-09-16`
- `fed:statement-2026-09-16`
- `fed:vote-record-2025-10-29`
- `fed:vote-record-2025-12-10`
- `fed:vote-record-2026-01-28`
- `fed:vote-record-2026-03-18`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-06-17`
- `fed:vote-record-2026-07-29`
- `fed:vote-record-2026-09-16`
- `speech:barr:2026-09-29:barr20260929a-htm`
- `speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun`
- `speech:jefferson:2026-10-01:jefferson20261001a-htm`
- `speech:logan:2026-10-01:lkl261001`
- `speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech`
- `speech:waller:2026-10-08:waller20261008a-htm`
- `speech:warsh:2026-08-28:warsh20260828a-htm`
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf`
- `speech:williams:2026-07-15:wil260715`
- `speech:williams:2026-09-29:wil260929`

</details>

<details><summary>run-2 · 2026-09-16 · Hammack (28)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:implementation-note-2026-07-29`
- `fed:minutes-2026-07-29`
- `fed:roster`
- `fed:sep-2026-06-17`
- `fed:vote-record-2026-01-28`
- `fed:vote-record-2026-03-18`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-07-29`
- `speech:cook:2026-08-05:cook20260805a-htm`
- `speech:hammack:2025-11-06:sp-20251106-dual-mandate-on-economic-tightrope`
- `speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy`
- `speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar`
- `speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote`
- `speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right`
- `speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote`
- `speech:warsh:2026-07-14:warsh20260714a-htm`
- `speech:warsh:2026-07-29:fomcpresconf20260729-pdf`
- `speech:warsh:2026-08-28:warsh20260828a-htm`
- `speech:williams:2026-07-15:wil260715`

</details>

<details><summary>run-2 · 2026-09-16 · Williams (31)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:minutes-2026-07-29`
- `fed:roster`
- `fed:sep-2026-06-17`
- `fed:statement-2026-07-29`
- `fed:vote-record-2025-09-17`
- `fed:vote-record-2025-10-29`
- `fed:vote-record-2025-12-10`
- `fed:vote-record-2026-01-28`
- `fed:vote-record-2026-03-18`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-06-17`
- `fed:vote-record-2026-07-29`
- `speech:barr:2026-09-01:barr20260901a-htm`
- `speech:cook:2026-08-05:cook20260805a-htm`
- `speech:waller:2026-09-03:waller20260903a-htm`
- `speech:warsh:2026-07-14:warsh20260714a-htm`
- `speech:warsh:2026-07-29:fomcpresconf20260729-pdf`
- `speech:warsh:2026-08-28:warsh20260828a-htm`
- `speech:williams:2026-03-03:wil260303`
- `speech:williams:2026-05-04:wil260504`
- `speech:williams:2026-05-28:wil260528`
- `speech:williams:2026-07-15:wil260715`

</details>

<details><summary>run-2 · 2026-10-28 · Hammack (24)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:implementation-note-2026-09-16`
- `fed:minutes-2026-09-16`
- `fed:roster`
- `fed:sep-2026-09-16`
- `fed:statement-2026-09-16`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-07-29`
- `speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right`
- `speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote`
- `speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun`
- `speech:jefferson:2026-10-01:jefferson20261001a-htm`
- `speech:logan:2026-10-01:lkl261001`
- `speech:waller:2026-10-08:waller20261008a-htm`
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf`
- `speech:williams:2026-09-29:wil260929`

</details>

<details><summary>run-2 · 2026-10-28 · Williams (30)</summary>

- `econ:CES0500000003`
- `econ:CPIAUCSL`
- `econ:CPILFESL`
- `econ:DGS10`
- `econ:GDPC1`
- `econ:PAYEMS`
- `econ:PCEPI`
- `econ:PCEPILFE`
- `econ:UNRATE`
- `fed:implementation-note-2026-09-16`
- `fed:minutes-2026-09-16`
- `fed:roster`
- `fed:sep-2026-09-16`
- `fed:statement-2026-09-16`
- `fed:vote-record-2025-10-29`
- `fed:vote-record-2025-12-10`
- `fed:vote-record-2026-01-28`
- `fed:vote-record-2026-03-18`
- `fed:vote-record-2026-04-29`
- `fed:vote-record-2026-06-17`
- `fed:vote-record-2026-07-29`
- `fed:vote-record-2026-09-16`
- `speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun`
- `speech:jefferson:2026-10-01:jefferson20261001a-htm`
- `speech:logan:2026-10-01:lkl261001`
- `speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech`
- `speech:waller:2026-10-08:waller20261008a-htm`
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf`
- `speech:williams:2026-07-15:wil260715`
- `speech:williams:2026-09-29:wil260929`

</details>

