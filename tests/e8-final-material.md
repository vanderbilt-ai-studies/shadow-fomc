# E8 person check: final December runs (material shown to the owner)

*Simulation — not statements by Federal Reserve officials.* Members picked by `grade_reasoning.py sample` (seeded, not by hand).
For each member: its preferred move, its economy view and policy reasons as written, and **every** line of its own packet tagged with each id it cites (no selection, no truncation). The model grader's verdicts are not shown.

Mark **yes** if the economy view and preferred policy both follow from what it cites (small overreach is fine), **no** if either doesn't or a quote it relies on isn't there.

## 1. Philip N. Jefferson (run 1)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation is not cooling: headline PCE inflation rose to 3.84% and core PCE to 3.26% (12-month) in October, up from 3.37% and 3.0% in July, and CPI inflation rose to 3.72% in September. Growth is strong (Q3 real GDP 4.28% annualized) and the unemployment rate is low at 4.0%, though payroll gains are uneven (-6k in November). Wage growth eased to 2.97%. Longer-term inflation expectations remain stable, but inflation has been too high for too long and the risk of de-anchoring is rising. Risks to activity and employment are roughly balanced; inflation risks are to the upside. AI may raise the neutral rate, which would make a given policy rate less restrictive, though this is hard to gauge.

**Policy reasons:** His July condition for reconsidering the stance, that inflation does not start to cool, has been met: headline and core PCE inflation have risen since the summer. In November he said that if expectations risk becoming unanchored, a stronger reaction to inflation is warranted. The labor market is not weak enough to justify prioritizing employment. A gradual 25 bp step fits the Committee's baseline from October, which almost all participants shared, and he sees no case for a larger move while longer-term expectations remain stable.

**Every cited quote** (12 ids):

- `econ:PCEPI` (cited for economy + policy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:UNRATE` (cited for economy + policy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:CES0500000003` (cited for economy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `speech:jefferson:2026-10-01:jefferson20261001a-htm` (cited for economy + policy):
    - "Monetary Policy Considering the economic conditions that persisted through mid-September, the FOMC voted last month to raise the target range for the federal funds rate by a 1/4 percentage point to 3-3/4 to 4 percent as shown in figure 8."
    - "While I view the risks to both economic activity and employment as roughly balanced at this point, I see upside risks to inflation."
    - "Then, I will discuss the FOMC's policy decision last month and offer a few thoughts on how I will assess the appropriate future path of monetary policy."
    - "However, if the AI buildout supports even stronger economic growth than in my baseline forecast, the unemployment rate may fall further, resulting in tighter labor market conditions."
    - "Inflation Turning to the price-stability side of our mandate, I will start by acknowledging that inflation has been too high for too long."
    - "Most measures of longer-term inflation expectations, however, have remained stable at levels consistent with 2 percent inflation."
    - "But if actual inflation remains above our target, then households and businesses may eventually stop believing that we will return inflation to 2 percent."
    - "This potential uncertainty could lead to a rise in longer-term inflation expectations and affect wage- and price-setting decisions, and I am committed to avoiding this outcome."
- `speech:jefferson:2026-11-13:jefferson20261113a-htm` (cited for economy):
    - "Conversely, if the neutral rate declines, then policy effectively becomes more restrictive."
    - "Over the medium term, the supply of these goods should catch up, and the broader boost to aggregate productivity from adoption should materialize.19 Both of those developments should ease the upward pressure on prices we see today."
    - "One risk to my baseline outlook is that the new technology could displace workers much faster than they can adapt and retrain, which could result in an increase in unemployment."
    - "If the neutral rate rises, then for any given level of the federal funds rate, policy effectively becomes more accommodative."
    - "If the new technology leads to permanently higher levels of productivity growth, it may increase firms' desire to invest and, hence, their demand for funding, raising the level of interest rates."
    - "However, predicting changes in the neutral rate of interest is challenging, given the historically noisy relationship between productivity growth and real interest rates."
    - "Most measures of longer-term inflation expectations, however, have remained stable at levels consistent with 2 percent inflation."
    - "At the FOMC policy meeting last month, I joined the majority of my colleagues in voting to hold the federal funds rate steady, as shown in figure 7."
- `speech:jefferson:2026-11-19:jefferson20261119a-htm` (cited for economy + policy):
    - **Philip N. Jefferson** (2026-11-19): "If inflation expectations risk becoming unanchored, a stronger reaction to inflation is warranted." "If price pressures are contained, it may be prudent to prioritize downside risks to employment."
    - "If inflation expectations risk becoming unanchored, a stronger reaction to inflation is warranted."
    - "If price pressures are contained, it may be prudent to prioritize downside risks to employment."
- `speech:jefferson:2026-07-16:jefferson20260716a-htm` (cited for policy):
    - "That said, in a scenario where actual inflation does not start to cool down soon, I believe that it could be appropriate to reconsider our current policy stance to ensure we fulfill our commitment to deliver price stability."
    - "The answer depends on the relative size of the economic costs arising from deviations of inflation and employment from their respective longer-run goals and the balance of risks on both sides of our dual mandate.4 If inflation expectations risk becoming unanchored, then a stronger reaction to the inflation side of our mandate may be warranted."
    - "Conversely, if inflationary pressures do not intensify and inflation expectations remain well anchored, then it may be prudent to prioritize the downside risks to output and employment."
    - "If AI indeed raises the neutral rate, then for any given level of the federal funds rate, policy effectively becomes more accommodative."
    - "Conversely, if AI-related developments cause r* to decline, policy effectively becomes more restrictive."
    - "Policymakers must remain attentive to developments to ensure that the stance of monetary policy remains appropriately calibrated and to help the economy smoothly transition to a new equilibrium."
    - "Fortunately, our current policy stance leaves us well positioned to respond to economic developments based on the incoming data, the evolving outlook, and the balance of risks."
- `fed:minutes-2026-10-28` (cited for policy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."

## 2. Kevin Warsh (run 1)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Underlying inflation is not moving toward 2 percent; it is drifting up. Core PCE inflation rose from 3.00 percent (July) to 3.26 percent (October) year over year, and the September and October monthly readings ran at roughly 3.5-4 percent annualized. Headline PCE is 3.84 percent, pushed up by energy. Activity is strong: real GDP grew at a 4.3 percent annual rate in Q3, and capex and consumer spending are robust. Unemployment edged down to 4.0 percent even though payroll gains are uneven. Wage growth has slowed to about 3 percent, but he treats wages as an unreliable guide to inflation. Financial conditions are not restrictive in his view. Long yields have risen to about 5.1 percent, and the minutes flag concerns about fiscal and financial-stability interactions. Risks to inflation are tilted to the upside.

**Policy reasons:** His standard is confidence that underlying inflation is moving to 2 percent clearly and at sufficient speed. The data fail that test, because core PCE has accelerated since the September hike. In October the Committee held to gather more information. That information is now in, and it is unfavorable. Almost all participants already judged further firming likely appropriate. A 25 bp step continues the gradual tightening path. It matches market pricing, so it avoids a surprise to markets he wants to keep informative, and it avoids the larger, more disruptive move a few participants warned further delay could force.

**Every cited quote** (14 ids):

- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:PCEPI` (cited for economy + policy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:CPILFESL` (cited for economy):
    - **Core CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 336.121, 2026-06 336.065, 2026-07 336.789, 2026-08 337.765, 2026-09 338.896, 2026-10 339.9. Percent change from 12 months earlier: 2026-04 2.74, 2026-05 2.82, 2026-06 2.57, 2026-07 2.47, 2026-08 2.45, 2026-09 2.57
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:UNRATE` (cited for economy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:CES0500000003` (cited for economy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `econ:DGS10` (cited for economy):
    - **10-year Treasury yield**, as of 2026-12-07 (vintage 2026-12-04): 2026-11 4.85, 2026-11 4.94, 2026-11 4.93, 2026-12 5.06, 2026-12 5.07, 2026-12 5.08
- `fed:minutes-2026-10-28` (cited for economy + policy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."
- `speech:warsh:2026-10-28:fomcpresconf20261028-pdf` (cited for economy + policy):
    - "This morning, the FOMC decided to maintain the target rate for the federal funds rate at 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate."
    - "The Committee believes that the accumulation of more information will help it determine the policy stance appropriate to ensure a timely return of inflation to the 2 percent goal."
    - "The Committee will deliver price stability."
    - "We’re going to be able to figure out what’s the appropriate protocol as part of this package that we started to deliver five months ago to deliver price stability."
    - "You probably heard me say this: We will deliver price stability—no ifs, ands, or buts."
    - "There’s been a stable correlation between oil prices as they’ve moved up this year, generally, and interest rates—not the interest rates that we control but interest rates set in the market."
    - "At each policy meeting, my colleagues and I assess the economy by looking out the window—it’s what we call “interrogating reality”—to gauge what’s really going on."
    - "The GDP increase in the first half of this year was revised up from an earlier estimate of 1.8 percent up to 2.4 percent."
    - "And the third quarter appears to have brought an even more rapid advance, led by healthy consumer spending, likely running above 3 percent growth, and business investment—investment, likely rising at about a double-digit pace."
    - "Capital expenditures are at a historically high share of"
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf` (cited for economy):
    - "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate."
    - "This Committee will deliver price stability."
    - "But my commitment in June was to reaffirm to the American people, to anyone listening, that we will deliver price stability."
    - "Credit flows have been robust, particularly for businesses."
    - "And, as I said at the policy symposium in Jackson Hole, I would be hard pressed to describe broad financial conditions as restrictive."
    - "This view was widely shared by the Committee."
    - "Consider the geopolitical landscape of shocks and uncertainty, and you begin to appreciate the resilience of the"
- `speech:warsh:2026-08-28:warsh20260828a-htm` (cited for economy + policy):
    - "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment."
    - "They should draw their own conclusions; form their own expectations of output, employment, and inflation; and stay sharply attuned to risks."
    - "I'm not alone in noticing that forward guidance in 2021, to cite one example, might well have slowed the policy response to high inflation.10 In my term as Chairman, my colleagues and I will endeavor to construct more reliable models and more robust rules to guide policy decisions."
    - "The comparable measures from the consumer price index (CPI) are also elevated, as are the core measures of both PCE and CPI inflation."
    - "But in tracking underlying inflation, wage growth has not proven a reliable indicator of future inflation for a very long time.18 To try to gauge underlying inflation, I find it instructive to disaggregate the 199 individual components of the PCE price measure."
    - "What we need to judge is whether trends indicate upside inflation risks."
    - "Especially in light of recent developments, it is a credit to the Fed as an institution—and consistent with the best of the Fed's traditions—that market prices show confidence that we will deliver price stability."
    - "As Ravi Menon, former managing director of the Monetary Authority of Singapore, has observed: "The credibility of money is underpinned by this two-tier monetary structure where commercial banks create money and central banks preserve its value.""
    - "Or, as Kay and King put it, the question to ask is, "What is going on here?""
    - "Shapiro (2023), "How Much Do Labor Costs Drive Inflation?""
    - "FRBSF Economic Letter 2023-13 (Federal Reserve Bank of San Francisco, May 30)."
- `fed:statement-2026-10-28` (cited for policy):
    - Previous statement [fed:statement-2026-10-28]: The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote: / The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system. / Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little. / Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability. / Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.
- `speech:warsh:2026-07-29:fomcpresconf20260729-pdf` (cited for policy):
    - "Again, when you’ve achieved the other side of your mandate and you see underlying inflation falling, he’s more inclined to loosen policy."
    - "But if we’re trying to land the plane and deliver 2 percent inflation and we take a very useful source of information and we get it all fogged up by giving it our own forecast—by providing rolling commentary—I can assure you that we’re going to have less information—less ability to land the plane successfully and deliver price stability."
    - "You’ve heard this before, but we will deliver price stability."
    - "We’ll be continuing to watch that market information—see how it responds to incoming events—and that can help inform our decisionmaking when we meet in seven or eight weeks."
    - "We’re just trying to make sure that that source of information is as direct and unfiltered as possible."

## 3. John C. Williams (run 1)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation is well above target and has not abated: headline PCE rose to 3.84 percent and core PCE to 3.26 percent in October, with headline CPI at 3.72 percent in September. Growth is strong (Q3 real GDP 4.28 percent annualized), driven by AI-related investment and resilient spending. The labor market is roughly in balance rather than a source of inflation pressure: payroll gains are uneven and small on net, unemployment is 4.0 percent, and wage growth has eased to about 3 percent. Medium- and longer-term inflation expectations remain well anchored, and there is little evidence that tariff, geopolitical, and AI-related price effects are spreading into broader inflation, but supply-side inflation risks (Middle East conflict, supply bottlenecks) are skewed to the upside and AI investment demand could add further pressure.

**Policy reasons:** In September he said one further upward adjustment may be appropriate late this year if the economy evolved in line with his forecast; since October he has judged that the economy remained strong and inflation continued to run too high, with 'still work to do.' Inflation has moved up since the October hold, and policy must keep supply shocks from becoming persistent inflation or eroding anchored expectations. A 25 bp step keeps a gradual approach consistent with anchored expectations and no labor-market pressure on wages.

**Every cited quote** (11 ids):

- `econ:PCEPI` (cited for economy + policy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:UNRATE` (cited for economy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:CES0500000003` (cited for economy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `speech:williams:2026-11-23:wil261123` (cited for economy + policy):
    - **John C. Williams** (2026-11-23): "This conclusion is supported by a wide range of data on labor compensation, as well as the New York Fed’s HPW Labor Market Tightness Index.4 Importantly, survey- and market-based measures show that medium- and longer-term inflation expectations remain well anchored.5 Although the effects of tariffs, geopolitical conflicts, and the AI surge are showing up in prices of certain categories of goods, there is little evidence of these spilling over significantly into broader and more persistent inflation." "On the other hand, investment demand could accelerate further, leading to stronger growth and putting further upward pressure on inflation, especially if supply can’t keep up." "While AI risks are two-sided and roughly balanced, the supply-side risks to inflation, such as those related to the conflict in the Middle East and supply chain bottlenecks, are more clearly skewed to the upside." "There is still work to do to get that done."
    - "Inflation is currently about 3-1/2 percent, well above the FOMC’s definition for price stability of 2 percent.3 This high inflation is because over the past year and a half, a very unusual set of shocks has affected the economy, driven primarily by three factors."
    - "This conclusion is supported by a wide range of data on labor compensation, as well as the New York Fed’s HPW Labor Market Tightness Index.4 Importantly, survey- and market-based measures show that medium- and longer-term inflation expectations remain well anchored.5 Although the effects of tariffs, geopolitical conflicts, and the AI surge are showing up in prices of certain categories of goods, there is little evidence of these spilling over significantly into broader and more persistent inflation."
    - "On the other hand, investment demand could accelerate further, leading to stronger growth and putting further upward pressure on inflation, especially if supply can’t keep up."
    - "While AI risks are two-sided and roughly balanced, the supply-side risks to inflation, such as those related to the conflict in the Middle East and supply chain bottlenecks, are more clearly skewed to the upside."
    - "Monetary policy cannot move ships or reopen pipelines and refineries, but it can—and must—ensure that these shocks do not lead to broader or persistent inflationary dynamics or erode well-anchored inflation expectations."
    - "The statement released following the most recent FOMC meeting said: “The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee’s 2 percent goal.”6 The data that we have received since then show that the economy has remained strong and that inflation has continued to run too high."
    - "There is still work to do to get that done."
    - "Abel, Richard Deitz, Natalia Emanuel, and Nick Montalbano, “Businesses Are Using AI to Transform Work, Not Cut Jobs,” Federal Reserve Bank of New York Liberty Street Economics, September 1, 2026. 3 As measured by the Personal Consumption Expenditures (PCE) Price Index. 4 Federal Reserve Bank of New York, Heise, Pearce, Weber (HPW) Labor Market Tightness Index. 5 Federal Reserve Bank of New York, Survey of Consumer Expectations (October 2026). 6 Board of Governors of the Federal Reserve System, Federal Reserve issues FOMC statement, October 28, 2026."
- `fed:statement-2026-10-28` (cited for economy):
    - Previous statement [fed:statement-2026-10-28]: The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote: / The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system. / Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little. / Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability. / Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.
- `speech:williams:2026-09-29:wil260929` (cited for policy):
    - "If the economy evolves in a manner broadly consistent with my forecast, one further upward adjustment of the federal funds target range may be appropriate late this year to support a timelier return of inflation to target."
    - "The Fed defines price stability as 2 percent inflation over the longer run.3 At 3.7 percent, inflation is unquestionably too high."
    - "This conclusion is supported by a wide range of data on labor compensation, as well as the New York Fed’s HPW Labor Market Tightness Index.5 In addition, survey- and market-based measures show that inflation expectations remain well anchored.6 Importantly, although we are seeing the effects of tariffs, the conflicts, and the AI surge on prices of certain categories of goods, we have not seen evidence of these spilling over into broader and more persistent inflation."
    - "Monetary Policy and the Economic Outlook What does this all mean for monetary policy?"
    - "Given that context—and to support a timelier return to 2 percent inflation—the FOMC recently raised the target range for the federal funds rate by 1/4 of a percentage point to 3-3/4 to 4 percent.7 While monetary policy cannot move ships or reopen pipelines and refineries, it can diminish the risk that these supply shocks spill over into broader and more persistent inflation."
    - "With the policy action we took at our September meeting, there is no need for urgency, and we have time to gather more information."
    - "The accumulation of more data should provide greater clarity on the underlying trends in the economy and the associated risks to achieving our goals—and thereby the appropriate setting of monetary policy."
    - "But that is just my forecast, and time—and the totality of the data—will tell."
- `fed:minutes-2026-10-28` (cited for policy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."

## 4. Lisa D. Cook (run 2)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation is moving the wrong way. Headline PCE inflation rose to 3.84% and core PCE to 3.26% (12-month) in October, up from 3.0% core in July, with CPI at 3.72% in September. Growth is strong: real GDP grew 4.28% annualized in Q3, investment is robust, and the Chair describes broad financial conditions as not restrictive. Monthly payroll gains are uneven (-6k in November), but unemployment fell to 4.0% and wage growth eased to 2.97%, so the labor market does not look like the binding constraint. With inflation above target for more than five and a half years, she sees risks tilted clearly toward inflation, a widening positive output gap if policy holds, and a growing risk that higher inflation becomes entrenched in expectations.

**Policy reasons:** She dissented in October in favor of a 25 bp increase, saying that holding steady would widen the output gap and add to inflation pressure, and that the Committee lacks the luxury of patience. Since then core and headline PCE inflation have both risen and unemployment has edged down, so her case for tightening is stronger. She has said the labor market can handle higher rates. Her pattern is incremental 25 bp steps; a 50 bp move goes beyond what her own evidence supports, though a couple of participants floated it if data were unfavorable.

**Every cited quote** (14 ids):

- `econ:PCEPI` (cited for economy + policy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:UNRATE` (cited for economy + policy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:CES0500000003` (cited for economy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf` (cited for economy):
    - "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate."
    - "This Committee will deliver price stability."
    - "But my commitment in June was to reaffirm to the American people, to anyone listening, that we will deliver price stability."
    - "Credit flows have been robust, particularly for businesses."
    - "And, as I said at the policy symposium in Jackson Hole, I would be hard pressed to describe broad financial conditions as restrictive."
    - "This view was widely shared by the Committee."
    - "Consider the geopolitical landscape of shocks and uncertainty, and you begin to appreciate the resilience of the"
- `speech:cook:2026-11-20:cook20261120a-htm` (cited for economy + policy):
    - **Lisa D. Cook** (2026-11-20): "When trade relationships between major economies are altered, other countries must decide how to respond: whether to deepen commercial ties elsewhere, reconfigure supply chains, or wait for greater clarity before committing to new investment." "I preferred to raise the target range another 1/4 percentage point." "Two main reasons informed my decision to dissent."
    - "I preferred to raise the target range another 1/4 percentage point."
    - "When trade relationships between major economies are altered, other countries must decide how to respond: whether to deepen commercial ties elsewhere, reconfigure supply chains, or wait for greater clarity before committing to new investment."
    - "The Federal Open Market Committee in September raised the target range for the federal funds rate to 3-3/4 to 4 percent to support a timelier return to the 2 percent objective."
    - "Two main reasons informed my decision to dissent."
    - "As a result, holding our policy rate steady will lead to a positive and widening output gap and increasing inflationary pressure."
    - "Inflation has been above target for more than five and a half years, and every additional day poses greater risk that price- and wage-setters will adjust their inflation expectations upward."
    - "In a different environment, the Committee could afford to be patient, but I continue to believe that in this economic climate we do not have that luxury."
    - "Based on the most recent data available at the time, I saw risks to our mandate tilting toward inflation and noted that the longer inflation remains above target, the greater the probability that higher inflation will become entrenched in expectations."
- `speech:cook:2026-09-28:cook20260928a-htm` (cited for economy + policy):
    - "We could lower the federal funds rate in an attempt to bring down high unemployment, but that could risk fueling inflation."
    - "The labor market appears to be well positioned to handle an increase in rates."
    - "I will continue to monitor closely the speed, direction, and magnitude of AI development as I assess the economic outlook, the appropriate path of monetary policy, and financial stability."
    - "It is limited, because higher productivity not only raises the economy's potential supply but also raises demand through the expectation of higher future wages, better returns on investment, and the accompanying gains in wealth."
    - "This could happen. if the productivity gains were highly concentrated among higher-income consumers who tend to spend less of each additional dollar of income or wealth; if productivity gains are not passed on to wages because of low worker bargaining power; or if a painful stretch of job reallocation leaves unemployment higher and confidence lower, increasing households' precautionary savings."
    - "AI and the Labor Market While AI's implications for inflation are increasingly notable, the technology's potential effects on the labor market have long captured the public's attention and deserve policymakers' close study."
    - "In that case, we at the Fed would have limited tools."
- `speech:cook:2026-08-05:cook20260805a-htm` (cited for economy):
    - "Still, I would support an increase, if it becomes necessary to bring inflation down."
    - "Taken together, these developments have shifted the balance of risks toward inflation and away from the labor market."
    - "As I have described, inflation is too high, and I consider the risks to the inflation side of the dual mandate higher than the risks to the employment side at this point."
    - "If I do not see signs of continued disinflation soon, I am prepared to act."
    - "With five years of above-target inflation, the risk grows that higher inflation may become entrenched in price- and wage-setting behavior, leading to persistence that would be much harder for us to attack."
    - "Thus, while we might be able to afford to wait for longer in a different environment, we do not have that luxury in this one."
- `fed:vote-record-2026-10-28` (cited for policy):
    - | 2026-10-28 | 3.75–4.0 | +0 bp | 10–2 | Lisa D. Cook (rate, hawkish, +25 bp); Beth M. Hammack (rate, hawkish, +25 bp) | |
- `fed:statement-2026-10-28` (cited for policy):
    - Previous statement [fed:statement-2026-10-28]: The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote: / The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system. / Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little. / Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability. / Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.
- `fed:minutes-2026-10-28` (cited for policy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."

## 5. Anna Paulson (run 2)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation is too high and has been above target for years. Underlying inflation has moved up: 12-month core PCE rose from 3.00 percent in July to 3.26 percent in October, and headline PCE reached 3.84 percent on energy. Growth is strong, with Q3 real GDP at a 4.3 percent annual rate. The labor market is at or slightly beyond maximum employment, with unemployment at 4.0 percent in November, though payroll gains are uneven and wage growth eased to 2.97 percent. Risks to inflation are tilted to the upside from energy, geopolitics and AI-driven investment demand. Rising long yields (10-year above 5 percent) do some of the tightening but also signal concern about inflation and fiscal policy.

**Policy reasons:** She framed the October hold as 'a matter of pace, not direction', which works only if the Committee follows through on the tightening that markets expected. She said she would move more quickly if underlying inflation moves higher, and core PCE has since risen to 3.26 percent. With inflation above 2 percent for a long time, she gives more weight to the risk of overheating. With unemployment at 4.0 percent, the labor-market cost looks limited. She prefers modest, gradual steps over 50 bp.

**Every cited quote** (13 ids):

- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:PCEPI` (cited for economy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:UNRATE` (cited for economy + policy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:CES0500000003` (cited for economy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `econ:DGS10` (cited for economy):
    - **10-year Treasury yield**, as of 2026-12-07 (vintage 2026-12-04): 2026-11 4.85, 2026-11 4.94, 2026-11 4.93, 2026-12 5.06, 2026-12 5.07, 2026-12 5.08
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech` (cited for economy + policy):
    - "That's why I supported raising the federal funds rate by 25 basis points at last week's meeting."
    - "Looking ahead, if conditions evolve as I expect, some modest further tightening may be warranted."
    - "Coming into the summer, I was asking myself whether policy was restrictive enough to deliver 2 percent inflation — or whether a somewhat higher federal funds rate might be needed."
    - "The unemployment rate was 4.3 percent in January and currently sits at 4.1 percent — a rate consistent with what I consider to be maximum employment."
    - "This recalibration brings policy closer to what I believe is needed to return inflation to 2 percent at a pace that appropriately balances inflation risks with risks to the labor market."
    - "But let me be clear: returning inflation to 2 percent is non-negotiable, and I will support the policy path that gets us there while carefully weighing risks to the labor market along the way."
- `speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference` (cited for economy + policy):
    - "Put simply, if inflation were at the 2-percent target, I would feel more comfortable being patient, keeping monetary policy on hold and waiting to see if a hypothetical growth surge puts upward pressure on inflation."
    - "If growth is above potential and threatens to create inflation, the funds rate should be above R*."
    - "If a negative shock to demand threatens high unemployment, the funds rate should be below R* to help offset the shock."
    - "Long-run R* provides a reference point that helps in assessing whether monetary policy is restrictive, accommodative, or neutral."
    - "If that’s the case, monetary policy does not need to adjust."
    - "But if it’s not the case and policy stays on hold, inflationary pressures could build."
    - "And, of course, in real time, we won’t know if the growth we are seeing is a reflection of productivity gains or overheating."
    - "But if inflation is above 2 percent and has been for some time, I would be more cautious."
    - "Meeting after meeting, FOMC members anticipated they would need to raise rates, expecting inflationary pressures to emerge."
- `fed:minutes-2026-10-28` (cited for economy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."
- `speech:paulson:2026-11-19:261119-money-marketeers-speech` (cited for policy):
    - **Anna Paulson** (2026-11-19): "All of that helps us deliver price stability and maximum employment." "In October, markets expected further tightening, so the pause did not leave policy behind where it needed to be." "That helps deliver price stability and maximum employment."
    - "All of that helps us deliver price stability and maximum employment."
    - "Guidance about the rate path is most valuable, I think, when the policy rate is near the zero lower bound, and the Committee's usual tool to fight a recession, lower rates, isn't available."
    - "There, guidance can be a promise to depart from the normal reaction function and keep rates lower for longer than economic conditions would otherwise call for.7 This should lower longer-term rates and give the Committee a way to provide stimulus when it can't cut the overnight rate."
    - "As I said in a speech earlier this month, I supported both decisions, and I see holding rates steady in October as a matter of pace, not direction.8 A pause like that works best when the direction of policy is well understood."
    - "In October, markets expected further tightening, so the pause did not leave policy behind where it needed to be."
    - "In that same speech, I said I would want to move more quickly if inflation expectations drift up, if wage pressures build, or if underlying inflation moves higher."
    - "If long-run inflation expectations are well anchored, it can be appropriate, though, to respond less, or not at all."
    - "Someone who understands only the standard rule might read that as going soft."
    - "That helps deliver price stability and maximum employment."
- `speech:paulson:2026-11-10:261110-81st-annual-field-meeting-capstone-speech` (cited for policy):
    - "I continue to believe monetary policy needs to be somewhat restrictive to bring inflation back to 2 percent."
    - "I supported the decision to raise rates in September, and I supported the decision to hold rates in October."
    - "I would want to act more quickly if inflation expectations drift up, if wage pressures build, or if underlying inflation moves higher."

## 6. Christopher J. Waller (run 2)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation remains too high and is not improving: core PCE inflation rose to 3.26 percent over the 12 months to October (from 3.00 in July), headline PCE to 3.84 percent, and monthly core CPI was about 0.30 percent in October after roughly 0.29 and 0.34 percent in August and September, which meets his stated 'around 0.3 percent or even higher' hot-data trigger. Growth is strong (Q3 real GDP 4.3 percent annualized). The labor market looks stable on the headline (unemployment 4.0 percent in November) but softer underneath: payrolls were flat to negative in three of the last five months and wage growth slowed to about 3.0 percent, consistent with his view that the labor market may be less healthy than the unemployment rate indicates. Market-based tightening expectations are in place; risks to inflation remain tilted up.

**Policy reasons:** On Nov 10 he said he was leaning toward a 25 bp hike in December even if October inflation improved, and that hikes markets have been led to expect must be carried out in a reasonable period or financial conditions loosen undesirably. October core CPI came in near 0.3 percent, which by his own rule means a 50 bp move 'should be considered'; he would raise that option, but the softening payroll and wage data and his concern about labor-market health lead him to prefer 25 bp now with further tightening signaled, rather than insist on 50.

**Every cited quote** (11 ids):

- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:PCEPI` (cited for economy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:CPILFESL` (cited for economy + policy):
    - **Core CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 336.121, 2026-06 336.065, 2026-07 336.789, 2026-08 337.765, 2026-09 338.896, 2026-10 339.9. Percent change from 12 months earlier: 2026-04 2.74, 2026-05 2.82, 2026-06 2.57, 2026-07 2.47, 2026-08 2.45, 2026-09 2.57
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:UNRATE` (cited for economy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy + policy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:CES0500000003` (cited for economy + policy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `speech:waller:2026-11-10:waller20261110a-htm` (cited for economy + policy):
    - "But inflation remains too high, so I will explain why I believe further tightening of monetary policy will be needed, sooner rather than later, to return inflation to a path that will reach 2 percent in the medium term."
    - "As I said in a speech a couple weeks before then, my rationale was that the Committee's communication about the likely tightening of policy had already led financial markets to price in some tightening.2 When this communication is clear and credible, what really matters is that those hikes are eventually carried out—it is not necessary, for example, to raise rates at consecutive meetings."
    - "If, however, the hikes are not carried out, markets will reduce expectations of rate hikes and rates will immediately fall, which would loosen monetary policy in an undesirable way."
    - "So, while the precise timing of the hikes doesn't matter, ensuring that the promised hikes are implemented in a reasonable period of time does."
    - "Workers in new jobs are less inclined to change jobs again, and that may be limiting job-switching."
    - "If this is a large factor, it may be temporary—workers are in their jobs for a median of three years before switching again, and we are nearing that threshold for the last of the pandemic job switchers."
    - "Both these developments may reflect a labor market that is not as healthy as the headline unemployment rate indicates, with implications for the longer-term path of monetary policy."
    - "If hires and separations are low because worker matches have improved, then this may be a boost to productivity and can be largely ignored in assessing the state of the labor market."
    - "This means that even if, as I expect, the monthly rate of inflation improves in October, I am leaning toward supporting an increase in our policy rate of 25 basis points at the FOMC's December meeting."
    - "But if the October CPI inflation data out later today are similar to the past two monthly readings—with core CPI inflation around 0.3 percent or even higher—then a stronger policy move may be needed."
    - "In that case, I believe a 50 basis point hike in the policy rate should be considered at the December meeting."
- `fed:minutes-2026-10-28` (cited for economy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."
- `speech:waller:2026-07-13:waller20260713a-htm` (cited for policy):
    - "When inflation is well above its target and the labor market is near full employment and stable, any serious policy rule calls for raising the policy rate to bring down inflation."
    - "While the main effect of higher rates then was to reduce vacancies—rather than employment—there is a much greater risk now that tighter monetary policy could drive up unemployment and even risk a recession.8 Another sign that the labor market isn't as tight is provided by data on nominal wage growth."
    - "But if inflation is above target and inflation expectations are unanchored, the central bank faces two problems—getting inflation back down and re-anchoring inflation expectations."
    - "This will typically require significantly larger and faster rate hikes for the same degree of above-target inflation."
    - "Furthermore, the hikes would need to be more persistent to keep inflation down and to re-anchor inflation expectations."

## 7. Beth M. Hammack (run 3)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation is too high, has persisted too long, and is moving the wrong way: headline PCE rose to 3.84% and core PCE to 3.26% y/y in October, up from 3.0% core in July; headline CPI was 3.72% in September. The labor market is stable near maximum employment (unemployment 4.0% in November, 4.1-4.2% since June), though payroll gains are uneven (-6k in November). Growth is strong (Q3 real GDP 4.28% annualized), with robust AI-related investment and financial conditions that do not look restrictive; 10-year yields have risen to about 5.08%. Risks to inflation are skewed to the upside from energy and demand; downside labor-market risk is present but secondary.

**Policy reasons:** She dissented for a 25 bp hike in July and October and said in November that policy must move to a restrictive stance to return inflation to 2 percent in a timely manner and avoid an inflationary mindset taking hold. Core PCE inflation has risen further since October while unemployment is at or below her estimate of maximum employment, so under her reaction function another increase is warranted. She prefers incremental 25 bp steps rather than a larger move.

**Every cited quote** (15 ids):

- `econ:PCEPI` (cited for economy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `econ:UNRATE` (cited for economy + policy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:DGS10` (cited for economy):
    - **10-year Treasury yield**, as of 2026-12-07 (vintage 2026-12-04): 2026-11 4.85, 2026-11 4.94, 2026-11 4.93, 2026-12 5.06, 2026-12 5.07, 2026-12 5.08
- `fed:statement-2026-10-28` (cited for economy):
    - Previous statement [fed:statement-2026-10-28]: The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote: / The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system. / Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little. / Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability. / Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.
- `fed:minutes-2026-10-28` (cited for economy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."
- `speech:hammack:2026-11-05:sp-20261105-reserve-currencies-and-stablecoins` (cited for economy + policy):
    - "Headline PCE inflation was 3.6 percent in September, and core PCE inflation was 3.1 percent."
    - "I expect that monetary policy will need to move to a restrictive stance to bring inflation back to 2 percent in a timely manner."
    - "This strategy would also reduce the risk of having policy fall behind where it needs to be and an inflationary mindset take hold."
- `speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote` (cited for economy + policy):
    - "At this week’s meeting of the Federal Open Market Committee (FOMC), I dissented in favor of raising the federal funds rate."
    - "Inflation has been too high for too long."
    - "In my view, now is the time for the FOMC to act to speed the return of PCE inflation to our 2 percent objective and deliver on our commitment to price stability for the American people."
    - "The longer that high inflation persists, the more challenging and costly it can be to bring it back down."
    - "Inflation has remained stubbornly above 2 percent for more than five years, and I am not confident it will return to our objective on its own."
    - "Supply-side factors, including energy prices, have boosted inflation this year, but I see inflationary pressures coming from the demand side of the economy, as well."
    - "What I have heard from across the Fourth Federal Reserve District reinforces this view: Businesses describe pricing pressures as broadening rather than fading, and consumers are expressing despair over persistently higher prices."
    - "Given the stability of the labor market, with the unemployment rate near my estimate of maximum employment, I view high inflation as the more pressing problem."
    - "A higher federal funds rate would help restrain economic activity and reduce inflationary pressures."
    - "I preferred to move at our recent meeting because I did not see the current policy stance as appropriately restrictive."
    - "A wide range of viewpoints is critical to any deliberative process, and I appreciate the robustness of our monetary policy discussions."
    - "I look forward to continuing to work with my fellow FOMC colleagues to deliver on our mandate of maximum employment and price stability."
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf` (cited for economy):
    - "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate."
    - "This Committee will deliver price stability."
    - "But my commitment in June was to reaffirm to the American people, to anyone listening, that we will deliver price stability."
    - "Credit flows have been robust, particularly for businesses."
    - "And, as I said at the policy symposium in Jackson Hole, I would be hard pressed to describe broad financial conditions as restrictive."
    - "This view was widely shared by the Committee."
    - "Consider the geopolitical landscape of shocks and uncertainty, and you begin to appreciate the resilience of the"
- `fed:vote-record-2026-07-29` (cited for policy):
    - | 2026-07-29 | 3.5–3.75 | +0 bp | 9–3 | Beth M. Hammack (rate, hawkish, +25 bp); Neel Kashkari (rate, hawkish, +25 bp); Lorie K. Logan (rate, hawkish, +25 bp) | |
- `fed:vote-record-2026-10-28` (cited for policy):
    - | 2026-10-28 | 3.75–4.0 | +0 bp | 10–2 | Lisa D. Cook (rate, hawkish, +25 bp); Beth M. Hammack (rate, hawkish, +25 bp) | |
- `speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun` (cited for policy):
    - "Based on current conditions, forecasts, and risks to the inflation side of our mandate, I believe a restrictive policy stance will be needed for us to reach our destination in a timely fashion."
    - "For example, when inflation is too high, monetary policymakers tend to raise interest rates to bring inflation back down."
    - "The original Taylor rule provides one reaction function that relates the federal funds rate to the equilibrium real rate, inflation, and the state of the real economy."
    - "Forward guidance is a specific tool: an explicit commitment about the future path of policy, typically deployed when the federal funds rate is at the effective lower bound, like it was following the financial crisis."
    - "The Center also produces alternative inflation measures—median CPI, trimmed-mean CPI, and median PCE inflation among them—in an attempt to remove some of the volatility from inflation measures and extract the medium-term inflation trend."
    - "They are likely to be more persistent and usually require a more restrictive policy to reign them in."

## 8. Lorie K. Logan (run 3)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Inflation is not on course to 2 percent and has moved the wrong way since the September hike: headline PCE rose to 3.84 percent and core PCE to 3.26 percent over the 12 months to October, and CPI to 3.72 percent in September. Growth is strong (Q3 real GDP 4.28 percent annualized) and unemployment is low at 4.0 percent, though payroll gains are uneven. Long-run inflation expectations remain near 2 percent, but strong growth and resilient spending signal policy is not restrictive, and higher long-term yields mainly reflect investors' view that policy has more work to do. Risks to inflation are to the upside.

**Policy reasons:** In October she estimated that the range needed to rise another 50 basis points or more, and in November she said tighter policy will be necessary and policy must become more restrictive, not less. Since then, inflation data have been unfavorable. Her pattern is to favor modest 25 bp steps now so that sharper action is not needed later, so she prefers +25 bp at this meeting and expects more to follow.

**Every cited quote** (12 ids):

- `econ:PCEPI` (cited for economy + policy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:UNRATE` (cited for economy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:DGS10` (cited for economy):
    - **10-year Treasury yield**, as of 2026-12-07 (vintage 2026-12-04): 2026-11 4.85, 2026-11 4.94, 2026-11 4.93, 2026-12 5.06, 2026-12 5.07, 2026-12 5.08
- `speech:logan:2026-11-10:lkl261110` (cited for economy + policy):
    - "Tighter policy will be necessary to appropriately balance the outlook and risks for inflation and employment."
    - "Market- and survey-based measures of long-run inflation expectations are near 2 percent, indicating the public trusts the FOMC to deliver price stability."
    - "In my remarks today, I’ll describe my outlook for economic activity, employment and inflation, then discuss how I believe monetary policy should adjust to sustainably achieve both of the FOMC’s mandated goals."
    - "Turning to price stability, the FOMC targets an annual inflation rate of 2 percent as measured by the PCE price index."
    - "When shoppers, workers, business leaders and investors expect inflation to be on target, those expectations establish an anchor that helps keep inflation on target."
    - "But because monetary policy takes time to affect the economy, what matters for policy decisions today is where inflation is going, not where it’s been."
    - "So, the higher market rates are more a message that investors believe monetary policy has work to do than an independent headwind for activity."
- `speech:logan:2026-10-01:lkl261001` (cited for economy + policy):
    - "The FOMC took an important first step at our September meeting by raising the target range for the federal funds rate 25 basis points."
    - "Still, I currently estimate the target range needs to rise an additional 50 basis points or more to appropriately balance the outlook and risks for our dual mandate goals."
    - "But higher term premiums can slow the economy, reducing the need to tighten monetary policy."
    - "Strong growth and resilient consumer spending are signs monetary policy is not restrictive."
- `speech:logan:2026-10-30:lkl261030` (cited for economy):
    - "The Fed’s main monetary policy tool in normal circumstances is the target range for the federal funds rate."
    - "Turning to price stability, the FOMC aims for an annual inflation rate of 2 percent as measured by the price index for personal consumption expenditures, or PCE."
    - "The FOMC targets the overall inflation rate, but headline inflation includes some volatile prices that aren’t good guides to what will happen in the future."
    - "For example, core PCE inflation excludes food and energy prices, which have relatively little predictive power for future overall inflation."
    - "Rates rose mainly because investors expect stronger nominal growth and higher neutral interest rates."
    - "So, the higher market rates are more a message that investors believe monetary policy has work to do than an independent headwind for activity."
- `speech:logan:2026-07-31:nr260731dissent` (cited for economy + policy):
    - "Inflation does not appear to be on course to sustainably achieve the Federal Open Market Committee’s 2 percent target."
    - "More than five years after the post-pandemic surge, prices have continued to rise too rapidly."
    - "Every month of above-target inflation compounds the strain on the budgets of American families and businesses."
    - "Even after accounting for productivity gains and temporary supply shocks, inflation appears to be trending toward the mid-2’s, not all the way to 2 percent, and the risks are to the upside."
    - "In addition to its inflation target, the FOMC has a mandate to achieve maximum employment; the job market is solid and perhaps strengthening a bit."
    - "Labor, consumption and financial market conditions indicate that monetary policy is not restraining the economy."
    - "Without any policy restraint, inflation will likely continue to trend above target until there’s an unanticipated shock."
    - "The FOMC cannot count on unanticipated shocks to achieve its goals and can always adjust policy if unanticipated shocks occur."
    - "Modest action in the near term would reduce the likelihood of needing to take sharper action later."
    - "The FOMC’s policy framework, as described in the statement on longer-run goals and monetary policy strategy, also calls for a balanced approach to our Congressionally established price stability and maximum employment mandates."
    - "To better balance the outlook and risks for the Fed’s dual mandate goals, I would have preferred to increase interest rates by one-quarter percentage point at this week’s meeting."
- `speech:logan:2026-11-13:lkl261113` (cited for policy):
    - **Lorie K. Logan** (2026-11-13): "Extended Fedwire operations may further increase banks’ potential liquidity needs on days when the discount window is currently closed." "But precisely because the Treasury market is so liquid, market participants often sell Treasuries when they need to raise cash." "If too many traders do so simultaneously, they can overwhelm dealers’ capacity to intermediate, as happened in the dash for cash at the onset of the pandemic in 2020." "As I discussed in a speech earlier this week, it is necessary to make policy more restrictive, not less.[5] If Treasury market dysfunction emerged now, the FOMC would not have the luxury of using the same asset purchases to accomplish two goals."
    - "As I discussed in a speech earlier this week, it is necessary to make policy more restrictive, not less.[5] If Treasury market dysfunction emerged now, the FOMC would not have the luxury of using the same asset purchases to accomplish two goals."
    - "Extended Fedwire operations may further increase banks’ potential liquidity needs on days when the discount window is currently closed."
    - "But precisely because the Treasury market is so liquid, market participants often sell Treasuries when they need to raise cash."
    - "If too many traders do so simultaneously, they can overwhelm dealers’ capacity to intermediate, as happened in the dash for cash at the onset of the pandemic in 2020."
    - "The Fed can set whatever interest rate target will achieve our monetary policy goals, while supporting financial stability by lending freely at a rate consistent with that target."
    - "For example, in March 2023, the Fed simultaneously tightened monetary policy by raising interest rates in response to excessive inflation and offered the Bank Term Funding Program to address liquidity stresses at banks."

## 9. Kevin Warsh (run 3)

**Preferred move:** raise 25 bp, to 4.0–4.25%

**Economy view:** Underlying inflation is not moving to 2 percent; it is moving away. Core PCE inflation rose from 3.00 percent (July) to 3.26 percent (October) over 12 months, with monthly core gains near 0.3 percent in August-October, and headline PCE reached 3.84 percent. Activity is strong: real GDP grew 4.28 percent annualized in Q3, investment is robust, and unemployment is 4.0 percent, below the staff's longer-run estimate. Payroll gains are uneven, but unemployment is low and wage growth is easing to about 3 percent, which he does not treat as a reliable inflation signal anyway. Financial conditions are not restrictive, even with the 10-year yield above 5 percent. Inflation risks are skewed to the upside from energy, geopolitics and AI-driven investment demand.

**Policy reasons:** His stated test is whether underlying inflation is moving to the objective clearly and at sufficient speed; core PCE re-accelerating to 3.26 percent fails that test, so 'we have work to do.' October's hold was explicitly framed as gathering information, and that information turned out unfavorable. Almost all participants saw further firming as likely appropriate, consistent with the September SEP median of 4.125 for end-2026. Markets and the Desk survey already expect a December hike, so acting validates market prices rather than surprising them. He prefers a gradual 25 bp step over 50 bp, consistent with the Committee's gradual-firming approach.

**Every cited quote** (14 ids):

- `econ:PCEPILFE` (cited for economy + policy):
    - **Core PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- `econ:PCEPI` (cited for economy):
    - **PCE inflation**, as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- `econ:GDPC1` (cited for economy):
    - **Real GDP**, as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- `econ:UNRATE` (cited for economy):
    - **Unemployment rate**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4
- `econ:PAYEMS` (cited for economy):
    - **Nonfarm payrolls**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- `econ:CES0500000003` (cited for economy):
    - **Average hourly earnings**, as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- `econ:DGS10` (cited for economy):
    - **10-year Treasury yield**, as of 2026-12-07 (vintage 2026-12-04): 2026-11 4.85, 2026-11 4.94, 2026-11 4.93, 2026-12 5.06, 2026-12 5.07, 2026-12 5.08
- `econ:CPIAUCSL` (cited for economy):
    - **CPI inflation**, as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- `fed:minutes-2026-10-28` (cited for economy + policy):
    - "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027."
    - "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028."
    - "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift."
    - "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027."
    - "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices."
    - "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting."
    - "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting."
    - Minutes of the previous meeting [fed:minutes-2026-10-28]
    - "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate."
    - "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal."
    - "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments."
    - "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates."
    - "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings."
    - "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call."
    - "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner."
    - "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating."
    - "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later."
    - "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable."
    - "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely."
    - "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective."
    - "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable."
    - "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary."
    - "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks."
    - "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space."
    - "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage."
    - "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area."
    - "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate."
    - "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices."
    - "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period."
    - "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path."
    - "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets."
    - "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029."
- `speech:warsh:2026-08-28:warsh20260828a-htm` (cited for economy + policy):
    - "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment."
    - "They should draw their own conclusions; form their own expectations of output, employment, and inflation; and stay sharply attuned to risks."
    - "I'm not alone in noticing that forward guidance in 2021, to cite one example, might well have slowed the policy response to high inflation.10 In my term as Chairman, my colleagues and I will endeavor to construct more reliable models and more robust rules to guide policy decisions."
    - "The comparable measures from the consumer price index (CPI) are also elevated, as are the core measures of both PCE and CPI inflation."
    - "But in tracking underlying inflation, wage growth has not proven a reliable indicator of future inflation for a very long time.18 To try to gauge underlying inflation, I find it instructive to disaggregate the 199 individual components of the PCE price measure."
    - "What we need to judge is whether trends indicate upside inflation risks."
    - "Especially in light of recent developments, it is a credit to the Fed as an institution—and consistent with the best of the Fed's traditions—that market prices show confidence that we will deliver price stability."
    - "As Ravi Menon, former managing director of the Monetary Authority of Singapore, has observed: "The credibility of money is underpinned by this two-tier monetary structure where commercial banks create money and central banks preserve its value.""
    - "Or, as Kay and King put it, the question to ask is, "What is going on here?""
    - "Shapiro (2023), "How Much Do Labor Costs Drive Inflation?""
    - "FRBSF Economic Letter 2023-13 (Federal Reserve Bank of San Francisco, May 30)."
- `speech:warsh:2026-09-16:fomcpresconf20260916-pdf` (cited for economy):
    - "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate."
    - "This Committee will deliver price stability."
    - "But my commitment in June was to reaffirm to the American people, to anyone listening, that we will deliver price stability."
    - "Credit flows have been robust, particularly for businesses."
    - "And, as I said at the policy symposium in Jackson Hole, I would be hard pressed to describe broad financial conditions as restrictive."
    - "This view was widely shared by the Committee."
    - "Consider the geopolitical landscape of shocks and uncertainty, and you begin to appreciate the resilience of the"
- `speech:warsh:2026-10-28:fomcpresconf20261028-pdf` (cited for economy + policy):
    - "This morning, the FOMC decided to maintain the target rate for the federal funds rate at 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate."
    - "The Committee believes that the accumulation of more information will help it determine the policy stance appropriate to ensure a timely return of inflation to the 2 percent goal."
    - "The Committee will deliver price stability."
    - "We’re going to be able to figure out what’s the appropriate protocol as part of this package that we started to deliver five months ago to deliver price stability."
    - "You probably heard me say this: We will deliver price stability—no ifs, ands, or buts."
    - "There’s been a stable correlation between oil prices as they’ve moved up this year, generally, and interest rates—not the interest rates that we control but interest rates set in the market."
    - "At each policy meeting, my colleagues and I assess the economy by looking out the window—it’s what we call “interrogating reality”—to gauge what’s really going on."
    - "The GDP increase in the first half of this year was revised up from an earlier estimate of 1.8 percent up to 2.4 percent."
    - "And the third quarter appears to have brought an even more rapid advance, led by healthy consumer spending, likely running above 3 percent growth, and business investment—investment, likely rising at about a double-digit pace."
    - "Capital expenditures are at a historically high share of"
- `fed:statement-2026-10-28` (cited for policy):
    - Previous statement [fed:statement-2026-10-28]: The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote: / The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system. / Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little. / Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability. / Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.
- `fed:sep-2026-09-16` (cited for policy):
    - Latest SEP (2026-09-16) [fed:sep-2026-09-16]: | Variable | 2026 | 2027 | 2028 | 2029 | Longer run | / | --- | --- | --- | --- | --- | --- | / | Change in real GDP median | 2.3 | 2.4 | 2.2 | 2.1 | 2.0 | / | Unemployment rate median | 4.1 | 4.1 | 4.1 | 4.1 | 4.2 | / | PCE inflation median | 3.7 | 2.3 | 2.1 | 2.0 | 2.0 | / | Core PCE inflation median | 3.4 | 2.5 | 2.2 | 2.0 |  | / | Federal funds rate median | 4.1 | 4.1 | 3.9 | 3.6 | 3.2 | / Federal funds rate dots (midpoint: count): 2026: 4.375×4, 4.125×12, 3.875×2; 2027: 4.375×8, 4.125×6, 3.625×3, 3.125×1; 2028: 4.125×4, 3.875×5, 3.625×3, 3.375×1, 3.125×4; 2029: 3.875×3, 3.625×7, 3.375×2, 3.125×4, 2.875×1; Longer run: 3.875×2, 3.750×1, 3.625×2, 3.500×2, 3.375×1, 3.250×2, 3.125×1, 3.000×6, 2.875×1 / Participants: Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of these 18 participants did not submit projections for 2028 and 2029.

