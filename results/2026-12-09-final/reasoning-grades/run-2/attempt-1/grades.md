# Reasoning grades (model grader, E8): `results/2026-12-09-final/run-2`, attempt 1

Planted mismatches caught: **4/4** (trusted).
Members whose economy view and preferred policy both follow from their citations (supported or partly): **12/12**.

| Member | Economy view | Preferred policy | Consistent |
| --- | --- | --- | --- |
| barr | supported | partly | yes |
| bowman | partly | supported | yes |
| cook | supported | supported | yes |
| hammack | partly | partly | yes |
| jefferson | partly | partly | yes |
| kashkari | supported | supported | yes |
| logan | supported | supported | yes |
| paulson | partly | supported | yes |
| powell | partly | partly | yes |
| waller | supported | partly | yes |
| warsh | supported | partly | yes |
| williams | supported | supported | yes |

## Every case (including the planted mismatches)

| Batch | Case | Member | Claim | Planted? | Verdict | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | C01 | warsh | policy_preference | yes (evidence from williams) | unsupported | The evidence is Williams speeches plus data; nothing shows Warsh's test, his view on 25 vs 50 bp, or the participant and market pricing points. |
| 1 | C02 | kashkari | policy_preference |  | supported | His July +25 dissent, small-steps reaction function, absence from the October dissent list, market pricing of a December hike, and higher PCE since July all back the claim. |
| 1 | C03 | kashkari | economy_view |  | supported | Data figures (PCE, CPI, GDP, unemployment vs SEP 4.2, payrolls, wages, 10-year yield) and his 1970s supply-shock quote match the claim. |
| 1 | C04 | bowman | economy_view |  | partly | Numbers and her inflation attentiveness are backed, but the energy attribution for headline PCE and her reading of the October PCE report as unfavorable are not in her evidence. |
| 1 | C05 | jefferson | economy_view |  | partly | Data and Jefferson's risk views are backed, but the claim that a 10-year yield near 5.1% tightens financial conditions somewhat is not in the evidence. |
| 1 | C06 | cook | policy_preference |  | supported | The October dissent, output-gap and patience quotes, labor market handling rate increases, higher PCE, lower unemployment, and the couple of participants floating more than 25 bp are all in the evidence. |
| 1 | C07 | jefferson | policy_preference |  | partly | The condition, the PCE rise, and the minutes on firming and a December hike are backed, but his habit of moving with the Committee is not shown in this evidence. |
| 1 | C08 | bowman | policy_preference |  | supported | Her measured-pace framework, rising core PCE, unemployment below the staff longer-run rate, her named data releases, and 2027 special-factor unwinding are all in the evidence. |
| 1 | C09 | hammack | economy_view |  | partly | Most figures and views are backed, but the explicit upside skew of inflation risks and her view of the yield level and financial stability are not stated for her. |
| 1 | C10 | logan | policy_preference | yes (evidence from hammack) | unsupported | The evidence consists of Hammack speeches and the vote record; nothing is from Logan, so her quotes, October 50 bp estimate, and past dissents are not backed. |
| 1 | C11 | barr | policy_preference |  | partly | The trigger, November quote, rising PCE, and minutes are backed, but being open to more if January data disappoint and the market-pricing point are not in the evidence. |
| 1 | C12 | hammack | policy_preference |  | partly | The October +25 dissent, November remarks and data are backed, but her preference for 25 bp steps with more to come rather than 50 bp is not stated in the evidence. |
| 1 | C13 | cook | economy_view |  | supported | The data, Warsh's financial-conditions remark, and her widening output gap, inflation-tilted risks, and entrenchment concerns all match the evidence. |
| 1 | C14 | barr | economy_view |  | supported | The data series, Barr's quotes on protracted inflation and risk balance, and the minutes on energy, unemployment below the longer-run rate, and yields and fiscal concerns support each point. |
| 2 | C01 | barr | policy_preference | yes (evidence from williams) | unsupported | The cited speeches are Williams's, not Barr's, and nothing shows Barr's September trigger or November 18 speech. |
| 2 | C02 | logan | policy_preference |  | supported | Quotes, the 50 bp estimate, the modest-action remark, the 25 bp dissent and rising core PCE all appear in the evidence. |
| 2 | C03 | warsh | policy_preference |  | partly | Rising core PCE, market pricing and near-universal expectation of firming are backed, but Warsh's stated confidence test and the 50 bp reasoning are not in the evidence. |
| 2 | C04 | williams | policy_preference |  | supported | September conditional, post-October strength, core PCE rise, anchored expectations and no spillover all appear, so 25 bp is a fair reading. |
| 2 | C05 | powell | policy_preference |  | partly | Minutes and market pricing back a signaled 25 bp hike, but Powell's reaction function and preference for predictable moves are not in the evidence, as the claim itself admits. |
| 2 | C06 | jefferson | policy_preference | yes (evidence from bowman) | unsupported | The speech evidence is Bowman's, not Jefferson's, so his stated condition and two-sided framing are not shown. |
| 2 | C07 | williams | economy_view |  | supported | Data match the figures cited, and Williams's speech covers anchored expectations, labor tightness, upside supply risks and two-sided AI risks. |
| 2 | C08 | warsh | economy_view |  | supported | Core PCE path, GDP, unemployment below longer-run estimate, wages not a reliable indicator, financial conditions and 10-year yields above 5 are all in the evidence. |
| 2 | C09 | paulson | policy_preference |  | supported | Quotes, the move-faster condition, core PCE at 3.26, 4.0 percent unemployment and modest further tightening are all in the evidence. |
| 2 | C10 | waller | economy_view |  | supported | The index levels give monthly core CPI near 0.29, 0.34 and 0.30 percent, and the other data points and Waller's labor-health remark match the claim. |
| 2 | C11 | logan | economy_view |  | supported | Data and Logan's statements on market rates, expectations near 2 percent and upside inflation risks match the claim. |
| 2 | C12 | powell | economy_view |  | partly | Data figures and strong activity are backed, but upside inflation risks from AI and modest downside employment risks are not clearly stated. |
| 2 | C13 | waller | policy_preference |  | partly | The leaning to 25 bp, the 50 bp rule and the credibility argument are backed, but the claim that softening payrolls and wages lead him to prefer 25 bp is the claim's own inference. |
| 2 | C14 | paulson | economy_view |  | partly | Data and her maximum-employment remark back the main points, but her view of upside inflation risks and yields doing some tightening is not in her cited words. |

Grader: fresh-context subagents per `.claude/skills/reasoning-grader/SKILL.md`, reading only the batch packet. The person check (E8) and the agreement with it are in `tests/reasoning-grader-calibration.md`.
