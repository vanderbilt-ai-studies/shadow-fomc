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

## Baselines (D31)

| Predictor | Votes right | Mean dissent Brier |
| --- | --- | --- |
| Model (voting rule / dissent likelihood) | 9 of 10 | n/a (no likelihoods) |
| Baseline 1: everyone votes with the majority | 10 of 10 | 0.026 |
| Baseline 2: last meeting's dissenters dissent again | 9 of 10 | 0.034 |

Baseline probabilities come from each snapshot's own 12-month vote records (D31): September base rate 16.7%, repeat rate 46.2%, fresh rate 12.7% (last dissenters: Hammack, Kashkari, Logan); October base rate 15.6%, no dissenters at the previous meeting, so baseline 2 equals baseline 1.

Batch 1 predates D30, so there are no model probabilities and no model Brier score. Pilot (digest-run-3, Hammack and Williams) for reference:

| Predictor | Votes right | Mean dissent Brier |
| --- | --- | --- |
| Model (voting rule / dissent likelihood) | 4 of 4 | n/a (no likelihoods) |
| Baseline 1: everyone votes with the majority | 3 of 4 | 0.198 |
| Baseline 2: last meeting's dissenters dissent again | 2 of 4 | 0.256 |

**All 12 members (24 member-meetings):** model **21 of 24**; baseline 1 (everyone with the majority) **22 of 24**; baseline 2 (last dissenters dissent again) **19 of 24**. **On vote accuracy the model does not beat the simplest baseline.** It beats baseline 2. There were only two actual dissents in these 24: the model caught Hammack's October dissent, which baseline 1 misses, and missed Cook's, which both baselines also miss. Its two other errors are a false dissent (Logan, October) and an `unclear` (Kashkari, October). On Brier score, where model probabilities exist (batch 2), the model (0.121) is worse than baseline 1 (0.095) and baseline 2 (0.111). Its confident Cook miss costs more than the baselines' low flat rates. The scoring criteria are unchanged (D31).
