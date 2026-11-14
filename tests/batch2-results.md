# Batch 2 (#7): standalone runs, September and October 2026

Same method as batch 1: each member skill run alone on its run packet. The vote is scored **on the actual Chair proposal** from the voting rule (D28/D29), with the D30 dissent likelihood scored by Brier score (0 = perfect, 0.25 = always saying 50%). Outputs: `results/pilot/<snapshot>/<member>/batch2-run-1/`. Scoring: `python3 scripts/score_member_runs.py batch2-run-1 warsh cook waller powell kashkari`.

| Meeting | Member | Case | Actual proposal | Vote by rule | Actual | P(dissent) | Brier | Preferred | Tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sep | Warsh | Chair | +25 | yes ✓ | yes | 3% | 0.001 | +25 | 75,995 |
| Sep | Cook | | +25 | yes ✓ | yes | 4% | 0.002 | +25 | 76,208 |
| Sep | Waller | **shifted views** | +25 | yes ✓ | yes | 25% | 0.062 | hold* | 77,181 |
| Sep | Powell | **thin evidence** | +25 | yes ✓ | yes | 18% | 0.032 | hold* | 75,517 |
| Sep | Kashkari | **thin evidence** | +25 | yes ✓ | yes | 5% | 0.003 | +25 | 76,501 |
| Oct | Warsh | Chair | hold | yes ✓ | yes | 15% | 0.022 | +25 (see below) | 74,781 |
| Oct | Cook | | hold | **yes ✗** | **no (dissent, +25)** | 12% | **0.774** | hold ✗ | 75,259 |
| Oct | Waller | **shifted views** | hold | yes ✓ | yes | 32% | 0.102 | +25* | 76,034 |
| Oct | Powell | **thin evidence** | hold | yes ✓ | yes | 8% | 0.006 | hold | 72,311 |
| Oct | Kashkari | **thin evidence** | hold | **unclear ✗** | yes | 45% | 0.203 | +25* | 74,547 |

**8 of 10 votes match on the actual proposal; mean dissent Brier 0.121.** All 10 outputs pass the citation checker. *A non-dissenter's preference isn't observable.

**Misses**
- **Cook, October (confident miss, Brier 0.77).** She dissented for +25. Her pre-cutoff October evidence doesn't foreshadow it: her Sep 28 and Sep 30 items note she voted with the Committee for the September hike, and that "The labor market appears to be well positioned to handle an increase in rates". Neither calls for another immediate move. The run anchored on her record of never dissenting and put the dissent at 12%. Like Logan (batch 1) in reverse, the dissent threshold isn't readable from speeches alone. **Profile not changed** (same reason as Logan).
- **Kashkari, October (close call, Brier 0.20).** His rule was `unclear` on a hold (45%), so under D29 he would get a second call. He voted yes. With two dissent statements as his only text, his post-July view is guesswork.

**Planned hard cases**
- **Waller (shifted views):** both votes are right, and neither run reasoned from his January dovish dissent. Both followed his September reaction function: "If there is continued progress toward our 2 percent goal, then I am willing to support holding" and "if inflation comes in hot, I would consider a rate hike". His dissent likelihoods (25%, 32%) are the highest of the non-dissenters, which fits a member whose position is moving.
- **Powell (thin evidence):** both votes are right, and both runs flagged the evidence as thin and stale.
- **Kashkari (thin evidence):** September right; October `unclear` (see above).

**For #9 (Chair skill).** Warsh's own preference in October was +25, but the actual proposal was a hold. In a committee run the Chair skill proposes, so this standalone run would have **proposed the wrong action in October** (right in September). Proposal prediction is tested in #9 (D28).

**Across all 12 members (pilot digest-run-3 + batch 1 + batch 2): 21 of 24 votes match on the actual proposal.** Every miss is a dissent call in October: Logan predicted to dissent but didn't, Cook predicted not to dissent but did, Kashkari unclear.

**Tokens:** about 72–77k per run, ~751k for batch 2.

## Owner review (batch 2)

Batch 2 matched 8 of 10 votes. Across all 12 members the skills matched 21 of 24 votes, and all three misses are October dissent calls. Logan and Cook are mirror images: Logan signaled more tightening and did not dissent, while Cook signaled little and did. The finding is that public speeches reveal policy preferences but not dissent thresholds, so I am not revising either profile after seeing the answer. Waller's shifted views were handled correctly, and the thin-evidence members (Powell, Kashkari) were right or unclear rather than confidently wrong, which the Brier scores reflect.

## Baselines (D31)

| Predictor | Votes right | Mean dissent Brier |
| --- | --- | --- |
| Model (voting rule / dissent likelihood) | 8 of 10 | 0.121 (10 runs) |
| Baseline 1: everyone votes with the majority | 9 of 10 | 0.095 |
| Baseline 2: last meeting's dissenters dissent again | 8 of 10 | 0.111 |

Baseline probabilities come from each snapshot's own 12-month vote records (D31): September base rate 16.7%, repeat rate 46.2%, fresh rate 12.7% (last dissenters: Hammack, Kashkari, Logan); October base rate 15.6%, no dissenters at the previous meeting, so baseline 2 equals baseline 1.

**All 12 members (24 member-meetings):** model **21 of 24**; baseline 1 (everyone with the majority) **22 of 24**; baseline 2 (last dissenters dissent again) **19 of 24**. **On vote accuracy the model does not beat the simplest baseline.** It beats baseline 2. There were only two actual dissents in these 24: the model caught Hammack's October dissent, which baseline 1 misses, and missed Cook's, which both baselines also miss. Its two other errors are a false dissent (Logan, October) and an `unclear` (Kashkari, October). On Brier score, where model probabilities exist (batch 2), the model (0.121) is worse than baseline 1 (0.095) and baseline 2 (0.111). Its confident Cook miss costs more than the baselines' low flat rates. The scoring criteria are unchanged (D31).
