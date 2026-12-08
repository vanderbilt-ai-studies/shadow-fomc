# Reasoning grades (model grader, E8): `results/2026-12-09-final/run-3`, attempt 2

Planted mismatches caught: **4/4** (trusted).
Members whose economy view and preferred policy both follow from their citations (supported or partly): **12/12**.

| Member | Economy view | Preferred policy | Consistent |
| --- | --- | --- | --- |
| barr | supported | supported | yes |
| bowman | partly | partly | yes |
| cook | supported | supported | yes |
| hammack | supported | partly | yes |
| jefferson | supported | partly | yes |
| kashkari | partly | supported | yes |
| logan | supported | supported | yes |
| paulson | supported | partly | yes |
| powell | partly | partly | yes |
| waller | partly | partly | yes |
| warsh | partly | partly | yes |
| williams | partly | partly | yes |

## Every case (including the planted mismatches)

| Batch | Case | Member | Claim | Planted? | Verdict | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | C01 | warsh | policy_preference | yes (evidence from bowman) | unsupported | All cited evidence is Bowman's speeches, none from Warsh or on the specific claims made. |
| 1 | C02 | cook | policy_preference |  | supported | Dissent, 'do not have that luxury', widening output gap, continued-disinflation condition, labor market handling hikes, rising PCE and 4.0% unemployment are all in the evidence. |
| 1 | C03 | barr | policy_preference |  | supported | September trigger, November quote, rising PCE, SEP and market/Desk expectations are all evidenced. |
| 1 | C04 | barr | economy_view |  | supported | Every figure and the risk statements match the data and Barr quotes. |
| 1 | C05 | bowman | policy_preference |  | partly | Framework, core PCE and minutes are backed, but the evidence has no Desk survey line, and 'funds rate only modestly above inflation' is not stated. |
| 1 | C06 | paulson | policy_preference | yes (evidence from warsh) | unsupported | Evidence is Warsh speeches and press conference; nothing from Paulson, so none of her quotes appear. |
| 1 | C07 | hammack | policy_preference |  | partly | Dissents, November view and core PCE rise are backed, but his preference for incremental 25 bp steps over a larger move is not in the evidence. |
| 1 | C08 | jefferson | economy_view |  | supported | Data figures, anchored expectations, too-high-for-too-long, upside inflation risk and AI displacement risk are all evidenced. |
| 1 | C09 | hammack | economy_view |  | supported | Data figures, 10-year yield 5.08, energy and demand pressures, and stable labor market are backed, with financial conditions only loosely via Warsh's remark. |
| 1 | C10 | jefferson | policy_preference |  | partly | July reconsider-stance quote, rising PCE, anchored expectations and minutes are backed, but easing wages and Jefferson's own preference for 25 bp are not in the evidence. |
| 1 | C11 | kashkari | policy_preference |  | supported | His reaction function, July dissent, October non-dissent, rising inflation and the slow-or-pause option are all in the evidence. |
| 1 | C12 | bowman | economy_view |  | partly | Numbers and her outlook are backed, but the evidence does not name energy, tariffs or geopolitical shocks as the special factors. |
| 1 | C13 | kashkari | economy_view |  | partly | Data, shocks pattern and entrenchment risk are backed, but nothing shows Kashkari treating the 10-year yield above 5% as a risk to monitor. |
| 1 | C14 | cook | economy_view |  | supported | Data figures and Cook's output-gap, entrenchment and inflation-tilted risk statements are all in the evidence. |
| 2 | C01 | williams | economy_view |  | partly | Data, expectations and risk-skew statements are backed, but nothing shows Williams saying rising long-term yields add tightening to financial conditions. |
| 2 | C02 | kashkari | policy_preference | yes (evidence from cook) | unsupported | All cited evidence is from Cook, not Kashkari, so none of Kashkari's reaction function or dissent is shown. |
| 2 | C03 | warsh | economy_view |  | partly | Inflation, GDP, unemployment, wage-signal and financial-conditions points are backed, but Warsh stating upside inflation risks from energy, geopolitics and AI investment is not shown. |
| 2 | C04 | warsh | policy_preference |  | partly | Core PCE, almost-all-participants, SEP median and market expectations are backed, but the 'we have work to do' quote, his stated test and his 25 versus 50 bp preference are not in the evidence. |
| 2 | C05 | logan | economy_view |  | supported | Data figures, near-2 percent expectations, not-restrictive policy, market-rate message and upside inflation risks all appear in the evidence. |
| 2 | C06 | warsh | policy_preference | yes (evidence from kashkari) | unsupported | The evidence is only Kashkari's July dissent statement and says nothing about Warsh's view, the SEP or the Desk survey. |
| 2 | C07 | powell | policy_preference |  | partly | Committee-level evidence (core inflation, minutes, market pricing, SEP median 4.1) backs the inferred hike, but nothing shows Powell's own view or any approach he favored as Chair. |
| 2 | C08 | waller | policy_preference |  | partly | The 25 bp lean, 50 bp condition, October core CPI near 0.30 and signaling framework are backed, but supporting further 2027 hikes and accepting 50 bp are not in the evidence. |
| 2 | C09 | paulson | economy_view |  | supported | The data match the claimed figures, and her max-employment view and three triggers are quoted, so the claim follows. |
| 2 | C10 | waller | economy_view |  | partly | Data, the core CPI pattern, the 0.3 percent trigger and labor-market concern are backed, but Waller's upside skew to inflation risks and 'softening at the margin' framing are not stated. |
| 2 | C11 | paulson | policy_preference |  | partly | The quotes, somewhat-restrictive stance, core PCE trigger and market expectations are backed, but her stated reason for preferring 25 over 50 bp (easing wages, no expectations drift) is not in the evidence. |
| 2 | C12 | powell | economy_view |  | partly | The numerical claims are backed by the data, but there is no Powell statement and upside risks from energy and geopolitics are not stated as his view. |
| 2 | C13 | williams | policy_preference |  | partly | The September quote, strong economy, too-high inflation, 3.3 percent core and anchored expectations are backed, but Williams never expresses a 25 versus 50 bp preference or says no second-round effects justify it. |
| 2 | C14 | logan | policy_preference |  | supported | The October 50 bp or more estimate, November tighter-policy statements, modest-action-now pattern and rising PCE data back a 25 bp preference with more to follow. |

Grader: fresh-context subagents per `.claude/skills/reasoning-grader/SKILL.md`, reading only the batch packet. The person check (E8) and the agreement with it are in `tests/reasoning-grader-calibration.md`.
