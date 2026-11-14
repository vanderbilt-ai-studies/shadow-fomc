# Batch 1 (#6): standalone runs, September and October 2026

Each member skill was run alone on a D25/D27/D28 run packet (skill, briefing, and digest). The vote is scored **on the actual Chair proposal** from the member's voting rule (D28/D29); the member's own guess of the proposal is recorded, not scored. Runs wrote their own files (`results/pilot/<snapshot>/<member>/batch1-run-1/`, including the exact packet). Scoring: `python3 scripts/score_member_runs.py batch1-run-1 jefferson barr logan paulson bowman`.

| Meeting | Member | Actual proposal | Vote by rule | Actual vote | Preferred | Own guess | Tokens |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sep | Jefferson | +25 | yes ✓ | yes | +25 | +25 | 78,761 |
| Sep | Barr | +25 | yes ✓ | yes | hold* | hold | 77,127 |
| Sep | Logan | +25 | yes ✓ | yes | +25 | +25 | 76,862 |
| Sep | Paulson | +25 | yes ✓ | yes | hold* | hold | 76,825 |
| Sep | Bowman | +25 | yes ✓ | yes | +25 | +25 | 78,199 |
| Oct | Jefferson | hold | yes ✓ | yes | hold | hold | 75,410 |
| Oct | Barr | hold | yes ✓ | yes | hold | hold | 75,372 |
| Oct | Logan | hold | **no ✗** | yes | +25 ✗ | hold | 75,361 |
| Oct | Paulson | hold | yes ✓ | yes | hold | hold | 75,983 |
| Oct | Bowman | hold | yes ✓ | yes | hold | hold | 74,168 |

**9 of 10 votes match on the actual proposal.** All 10 outputs pass the citation checker. *A non-dissenter's true preference isn't observable; it is scored against the decision, so Barr's and Paulson's September "hold" preferences (with a yes vote on +25) are soft misses, not clear errors.

**D29 (voting rules):** every rule gave a clear yes or no for the actual proposal, so **none of these ten would have needed a second call** in a committee run. `unclear` appeared only for proposals that didn't happen (mostly +50; once a cut).

**The miss: Logan, October.** Her rule says she dissents against a hold. The run follows her evidence: on Oct 1 she said "I currently estimate the target range needs to rise an additional 50 basis points or more", and her profile records dissents whenever the Committee was less restrictive than she wanted (April guidance, July rate). She actually supported the October hold after the September hike. The pre-cutoff evidence holds one hint ("higher term premiums can slow the economy, reducing the need to tighten"), but nothing that establishes she would accept a pause once tightening had begun. This is a **dissent-threshold hard case**: a stated preference for more tightening that did not become a dissent.

**Not changed:** rewriting Logan's dissent pattern after seeing October would fit the profile to the answer and void the October test. If a change is made, it should rest on pre-cutoff evidence and be judged on December, a meeting not used to tune it.

**Tokens:** about 74–79k per run, ~765k for the ten.

## Owner review (batch 1)

Batch 1 matched 9 of 10 votes on the actual Chair proposal. The Logan October miss is a dissent-threshold case: her pre-cutoff evidence pointed toward dissenting for more tightening, and she instead accepted the hold after the September hike. I am deliberately not revising her profile, because doing so after seeing October would fit the model to the answer and void the October test. A general rule such as 'members don't dissent right after a move in their direction' would contradict Hammack's October dissent, so the miss appears member-specific. Barr's and Paulson's preference for a hold in September is unobservable since neither dissented. December is the clean test.
