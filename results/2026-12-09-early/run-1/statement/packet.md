# STATEMENT PACKET — snapshot `2026-12-09-early`

# Statement writer (issue #8)

**Simulation — not statements by Federal Reserve officials.**

The FOMC writes each statement by **editing the previous one**, changing only what the decision and the
economy require. Do the same.

## Inputs (in your packet)
- The previous statement, word for word.
- The decision: proposal (action, basis points, new target range), the vote count, each dissenter with
  what they preferred, and the Chair's statement guidance.
- The shared briefing (economic data, minutes, market expectations).

## Rules
1. **Edit, don't rewrite.** Keep every sentence that is still accurate **word for word**. Change a sentence
   only when the decision or the data since the last meeting make it inaccurate, and change as little as
   possible.
2. **The decision sentence** must state the new target range exactly (fractions as the Fed writes them,
   e.g. "3-3/4 to 4 percent").
3. **The vote line** follows the previous statement's format: "approved the following statement for release
   by a N – M vote". If anyone dissented, end with a paragraph naming every dissenter and what they
   preferred, in the previous statement's style. If nobody dissented, use the previous format for a
   unanimous vote and drop the dissent paragraph.
4. Reflect the Chair's statement guidance (e.g. keep or drop a tightening bias) in the forward-looking
   sentence only.
5. Don't add views the decision doesn't support, and don't cite sources in the statement itself.

## Output
Write `statement.md` (the statement only, followed by a blank line and the simulation label) and
`notes.md` (one line per changed sentence: what changed and why, with item ids) to the output folder named
in your task, in one message with two Write calls. Then reply `done`.

## Previous statement [fed:statement-2026-10-28]

The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote:

The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system.

Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little.

Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability.

Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.

## Decision

- Proposal: raise_25 → target range 4 to 4-1/4 percent
- Vote: 12 – 0
- Dissenters: none
- Chair's statement guidance: none given

# Economic briefing — snapshot `2026-12-09-early`

Meeting 2026-12-08 to 2026-12-09; SEP meeting: yes. Fed-communication cutoff 2026-11-28; data cutoff 2026-11-28. Built mechanically (D25); quotes are verbatim with item ids.

## Roster [fed:roster]
Voters: Kevin Warsh, John C. Williams, Michael S. Barr, Michelle W. Bowman, Philip N. Jefferson, Neel Kashkari, Lorie K. Logan, Anna Paulson, Jerome H. Powell, Christopher J. Waller, Lisa D. Cook, Beth M. Hammack. Chair: Kevin Warsh; Vice Chair: John C. Williams.
Note: Roster is the previous meeting's voters; check for Board changes or alternates since then.

## Previous statement [fed:statement-2026-10-28]

The Federal Open Market Committee approved the following statement for release by a 10 – 2 vote:

The Committee decided to maintain the target range for the federal funds rate at 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system.

Economic activity is expanding at a strong pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little.

Inflation remains elevated. The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal. The Committee will deliver price stability.

Voting against the monetary policy action were Lisa D. Cook and Beth M. Hammack, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.

## Decisions and votes, last 12 months

| Meeting | Target range | Change | Vote | Dissents (type, lean, preferred) | Source |
| --- | --- | --- | --- | --- | --- |
| 2025-12-10 | 3.5–3.75 | -25 bp | 9–3 | Stephen I. Miran (rate, dovish, -50 bp); Austan D. Goolsbee (rate, hawkish, +0 bp); Jeffrey R. Schmid (rate, hawkish, +0 bp) | [fed:vote-record-2025-12-10] |
| 2026-01-28 | 3.5–3.75 | +0 bp | 10–2 | Stephen I. Miran (rate, dovish, -25 bp); Christopher J. Waller (rate, dovish, -25 bp) | [fed:vote-record-2026-01-28] |
| 2026-03-18 | 3.5–3.75 | +0 bp | 11–1 | Stephen I. Miran (rate, dovish, -25 bp) | [fed:vote-record-2026-03-18] |
| 2026-04-29 | 3.5–3.75 | +0 bp | 8–4 | Stephen I. Miran (rate, dovish, -25 bp); Beth M. Hammack (guidance, hawkish, +0 bp); Neel Kashkari (guidance, hawkish, +0 bp); Lorie K. Logan (guidance, hawkish, +0 bp) | [fed:vote-record-2026-04-29] |
| 2026-06-17 | 3.5–3.75 | +0 bp | 12–0 | none | [fed:vote-record-2026-06-17] |
| 2026-07-29 | 3.5–3.75 | +0 bp | 9–3 | Beth M. Hammack (rate, hawkish, +25 bp); Neel Kashkari (rate, hawkish, +25 bp); Lorie K. Logan (rate, hawkish, +25 bp) | [fed:vote-record-2026-07-29] |
| 2026-09-16 | 3.75–4.0 | +25 bp | 12–0 | none | [fed:vote-record-2026-09-16] |
| 2026-10-28 | 3.75–4.0 | +0 bp | 10–2 | Lisa D. Cook (rate, hawkish, +25 bp); Beth M. Hammack (rate, hawkish, +25 bp) | [fed:vote-record-2026-10-28] |

## Market expectations for this meeting (always included)

- "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027." [fed:minutes-2026-10-28]
- "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028." [fed:minutes-2026-10-28]
- "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift." [fed:minutes-2026-10-28]
- "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027." [fed:minutes-2026-10-28]
- "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices." [fed:minutes-2026-10-28]
- "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting." [fed:minutes-2026-10-28]
- "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting." [fed:minutes-2026-10-28]

## Latest SEP (2026-09-16) [fed:sep-2026-09-16]

| Variable | 2026 | 2027 | 2028 | 2029 | Longer run |
| --- | --- | --- | --- | --- | --- |
| Change in real GDP median | 2.3 | 2.4 | 2.2 | 2.1 | 2.0 |
| Unemployment rate median | 4.1 | 4.1 | 4.1 | 4.1 | 4.2 |
| PCE inflation median | 3.7 | 2.3 | 2.1 | 2.0 | 2.0 |
| Core PCE inflation median | 3.4 | 2.5 | 2.2 | 2.0 |  |
| Federal funds rate median | 4.1 | 4.1 | 3.9 | 3.6 | 3.2 |

Federal funds rate dots (midpoint: count): 2026: 4.375×4, 4.125×12, 3.875×2; 2027: 4.375×8, 4.125×6, 3.625×3, 3.125×1; 2028: 4.125×4, 3.875×5, 3.625×3, 3.375×1, 3.125×4; 2029: 3.875×3, 3.625×7, 3.375×2, 3.125×4, 2.875×1; Longer run: 3.875×2, 3.750×1, 3.625×2, 3.500×2, 3.375×1, 3.250×2, 3.125×1, 3.000×6, 2.875×1
Participants: Eighteen participants submitted information in conjunction with the September 15–16, 2026, meeting; one of these 18 participants did not submit projections for 2028 and 2029.

## Economic data (as first known on the as-of date)

- **Average hourly earnings** [econ:CES0500000003], as of 2026-11-27 (vintage 2026-11-06): 2026-05 37.49, 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.86, 2026-10 38. Percent change from 12 months earlier: 2026-05 3.34, 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.16, 2026-10 3.12
- **CPI inflation** [econ:CPIAUCSL], as of 2026-11-27 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- **Core CPI inflation** [econ:CPILFESL], as of 2026-11-27 (vintage 2026-11-10): 2026-05 336.121, 2026-06 336.065, 2026-07 336.789, 2026-08 337.765, 2026-09 338.896, 2026-10 339.9. Percent change from 12 months earlier: 2026-04 2.74, 2026-05 2.82, 2026-06 2.57, 2026-07 2.47, 2026-08 2.45, 2026-09 2.57
- **10-year Treasury yield** [econ:DGS10], as of 2026-11-27 (vintage 2026-11-27): 2026-11 5.07, 2026-11 5.04, 2026-11 4.92, 2026-11 4.92, 2026-11 4.91, 2026-11 4.85
- **Real GDP** [econ:GDPC1], as of 2026-11-27 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- **Nonfarm payrolls** [econ:PAYEMS], as of 2026-11-27 (vintage 2026-11-06): 2026-05 158861, 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159128, 2026-10 159293. Change from the previous month (thousands): 2026-05 63.0, 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 60.0, 2026-10 165.0
- **PCE inflation** [econ:PCEPI], as of 2026-11-27 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- **Core PCE inflation** [econ:PCEPILFE], as of 2026-11-27 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- **Unemployment rate** [econ:UNRATE], as of 2026-11-27 (vintage 2026-11-06): 2026-05 4.3, 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1

## Minutes of the previous meeting [fed:minutes-2026-10-28]

### Policy discussion (always included in full)
- "In their consideration of monetary policy at this meeting, most participants expressed support for maintaining the target range for the federal funds rate." [fed:minutes-2026-10-28]
- "Many of these participants pointed to benefits in accumulating additional information, which would help in determining the policy stance appropriate to ensure a timely return of inflation to the Committee's 2 percent goal." [fed:minutes-2026-10-28]
- "These participants cited the need to assess the durability of AI-related investment demand, the evolution of financing conditions, the transmission of the September rate increase to the economy, or geopolitical developments." [fed:minutes-2026-10-28]
- "A couple of participants noted that, at the current juncture, a gradual approach to policy firming would give businesses and households time to adjust to higher interest rates." [fed:minutes-2026-10-28]
- "Several participants emphasized that monetary policy's stance and the effects of that stance should be evaluated by considering the overall path of the federal funds rate over time rather than actions taken at individual meetings." [fed:minutes-2026-10-28]
- "Some participants observed that market-implied expectations of tightening steps in December and next year were broadly consistent with their assessments of the appropriate policy rate path, and several saw this alignment as reducing the risks associated with keeping the target range unchanged at this meeting." [fed:minutes-2026-10-28]
- "A few participants, while supporting maintaining the current target range for the federal funds rate, indicated that they viewed the decision as a close call." [fed:minutes-2026-10-28]
- "Many participants stressed the importance of clearly relaying the message that the decision to maintain the target range did not reflect a weakening of the Committee's commitment to returning inflation to 2 percent in a timely manner." [fed:minutes-2026-10-28]
- "Some participants favored an increase of 25 basis points in the target range at this meeting, emphasizing that inflation had remained too high and that they saw few signs of it abating." [fed:minutes-2026-10-28]
- "They judged that the current policy stance was not sufficiently restrictive, and a few of them warned that further delay risked allowing high inflation to become entrenched or necessitating a larger and more disruptive tightening later." [fed:minutes-2026-10-28]
- "A few participants observed that only a limited amount of additional data would become available in coming weeks, geopolitical uncertainty was unlikely to be substantially resolved in the near future, or the next inflation release was likely to be unfavorable." [fed:minutes-2026-10-28]
- "A few participants who favored an increase in the target range indicated that they could have supported no change in the federal funds rate provided that it was clearly understood by market participants that further tightening was likely." [fed:minutes-2026-10-28]
- "With regard to the outlook for monetary policy in the months ahead, almost all participants judged that, under their baseline outlooks for inflation and the labor market, further action to raise the target range for the federal funds rate—broadly consistent with the September Summary of Economic Projections—would likely be appropriate, in order to ensure a timely return of inflation to the 2 percent objective." [fed:minutes-2026-10-28]
- "A couple of participants noted that an increase of more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable." [fed:minutes-2026-10-28]
- "A few participants observed that inflation could prove more persistent than anticipated, in which case a shift to a more restrictive policy stance could become necessary." [fed:minutes-2026-10-28]
- "Participants remarked that future policy decisions would depend on the incoming data, the evolving outlook, and the balance of risks." [fed:minutes-2026-10-28]

### Other policy-relevant sentences
- "Some participants raised concerns about potential interactions among the level of government indebtedness, rising long-term yields, and financial stability, noting that the implications of adverse shocks for the economic outlook could be harder to gauge in a situation of diminished fiscal policy space." [fed:minutes-2026-10-28]
- "Several participants stressed that monetary policy was not the appropriate tool to address financial stability risks directly, though a couple of participants noted that monetary policy implementation choices could influence the nonbank sector's incentives to rely on leverage." [fed:minutes-2026-10-28]
- "With regard to policy rate expectations, the manager observed that the federal funds rate path implied by futures prices was little changed, on net, over the period, with little chance of a rate increase associated with this meeting but high probabilities assigned to a 25 basis point hike by year-end and two more by the summer of 2027." [fed:minutes-2026-10-28]
- "Expectations derived from the Open Market Desk Survey of Market Expectations (Desk survey) were somewhat lower, with the median participant expecting one rate hike in December and another one in March 2027, followed by a rate cut early in 2028." [fed:minutes-2026-10-28]
- "The Desk survey's median estimate of the longer-run nominal federal funds rate increased to about 3.4 percent; an increase in estimates of the longer-run real interest rate was believed to be the source of this upward shift." [fed:minutes-2026-10-28]
- "Market-implied policy rate paths in major advanced-economy central banks continued to indicate further policy tightening by the end of 2027." [fed:minutes-2026-10-28]
- "That said, whereas the U.S. policy rate path was little changed on net, market-implied policy rate paths in advanced foreign economies (AFEs) shifted down, in part reflecting perceptions of a less resilient economic outlook than in the U.S. and the AFEs' greater sensitivity to elevated energy prices." [fed:minutes-2026-10-28]
- "Increased investor concerns over fiscal prospects also weighed on policy rate expectations in the euro area." [fed:minutes-2026-10-28]
- "Money market conditions had remained stable over the period, with the effective federal funds rate staying 2 basis points below the interest on reserve balances (IORB) rate, and with repurchase agreement rates also averaging slightly below the IORB rate." [fed:minutes-2026-10-28]
- "Based on data from the consumer price index (CPI) and the producer price index, the staff estimated that price inflation—as measured by the 12-month change in the price index for total personal consumption expenditures (PCE)—rose to 3.6 percent in September, boosted by a rapid increase in consumer energy prices." [fed:minutes-2026-10-28]
- "In response to elevated inflation, and with real GDP growth holding up, several foreign central banks—including the Bank of Japan, the Reserve Bank of Australia, and central banks in several emerging market economies—raised their policy rates during the intermeeting period." [fed:minutes-2026-10-28]
- "The expected path of the federal funds rate implied by market quotes had exhibited considerable shifts over the period since the September FOMC meeting but ended the period little changed, with market pricing assigning a high probability to no change in the target range at this meeting." [fed:minutes-2026-10-28]
- "Option-implied volatility of short-term interest rates increased notably, consistent with greater investor uncertainty about the policy rate path." [fed:minutes-2026-10-28]
- "Conditions in short-term funding markets continued to be stable, with the September increase in the target range for the federal funds rate passing through promptly into overnight funding markets." [fed:minutes-2026-10-28]
- "The unemployment rate was expected to remain below the staff's estimate of its longer-run rate through 2029." [fed:minutes-2026-10-28]

## The Chair's recent communications (Kevin Warsh)

### 2026-11-16 · speech
Stance and key sentences:
Conclusion (always included):
- "Unintended Consequences of a Declining Population," American Economic Review, vol. 112 (November), pp. 3489–527." [speech:warsh:2026-11-16:warsh20261116a-htm]
- "Jones (2019), "Artificial Intelligence and Economic Growth," in Ajay Agrawal, Joshua Gans, and Avi Goldfarb, eds., The Economics of Artificial Intelligence: An Agenda (Chicago: University of Chicago Press, May), pp. 237–82." [speech:warsh:2026-11-16:warsh20261116a-htm]
- "Mundell (2000), "A Reconsideration of the Twentieth Century," American Economic Review, vol. 90 (June), pp. 327–40." [speech:warsh:2026-11-16:warsh20261116a-htm]
- "Warsh (2022), "Reinvigorating Economic Governance: Advancing a New Framework for American Prosperity," Hoover Institution Essay (Stanford, Calif.: Hoover Institution Press, March)." [speech:warsh:2026-11-16:warsh20261116a-htm]

### 2026-10-28 · press conference
Stance and key sentences:
- "This morning, the FOMC decided to maintain the target rate for the federal funds rate at 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "The Committee believes that the accumulation of more information will help it determine the policy stance appropriate to ensure a timely return of inflation to the 2 percent goal." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "The Committee will deliver price stability." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "We’re going to be able to figure out what’s the appropriate protocol as part of this package that we started to deliver five months ago to deliver price stability." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "You probably heard me say this: We will deliver price stability—no ifs, ands, or buts." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "There’s been a stable correlation between oil prices as they’ve moved up this year, generally, and interest rates—not the interest rates that we control but interest rates set in the market." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
Conclusion (always included):
- "At each policy meeting, my colleagues and I assess the economy by looking out the window—it’s what we call “interrogating reality”—to gauge what’s really going on." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "The GDP increase in the first half of this year was revised up from an earlier estimate of 1.8 percent up to 2.4 percent." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "And the third quarter appears to have brought an even more rapid advance, led by healthy consumer spending, likely running above 3 percent growth, and business investment—investment, likely rising at about a double-digit pace." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "Capital expenditures are at a historically high share of" [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]

### 2026-09-16 · press conference
Stance and key sentences:
- "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "This Committee will deliver price stability." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "But my commitment in June was to reaffirm to the American people, to anyone listening, that we will deliver price stability." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
Conclusion (always included):
- "Credit flows have been robust, particularly for businesses." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "And, as I said at the policy symposium in Jackson Hole, I would be hard pressed to describe broad financial conditions as restrictive." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "This view was widely shared by the Committee." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "Consider the geopolitical landscape of shocks and uncertainty, and you begin to appreciate the resilience of the" [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]

### 2026-08-28 · speech
Stance and key sentences:
- "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "They should draw their own conclusions; form their own expectations of output, employment, and inflation; and stay sharply attuned to risks." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "I'm not alone in noticing that forward guidance in 2021, to cite one example, might well have slowed the policy response to high inflation.10 In my term as Chairman, my colleagues and I will endeavor to construct more reliable models and more robust rules to guide policy decisions." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "The comparable measures from the consumer price index (CPI) are also elevated, as are the core measures of both PCE and CPI inflation." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "But in tracking underlying inflation, wage growth has not proven a reliable indicator of future inflation for a very long time.18 To try to gauge underlying inflation, I find it instructive to disaggregate the 199 individual components of the PCE price measure." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "What we need to judge is whether trends indicate upside inflation risks." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "Especially in light of recent developments, it is a credit to the Fed as an institution—and consistent with the best of the Fed's traditions—that market prices show confidence that we will deliver price stability." [speech:warsh:2026-08-28:warsh20260828a-htm]
Conclusion (always included):
- "As Ravi Menon, former managing director of the Monetary Authority of Singapore, has observed: "The credibility of money is underpinned by this two-tier monetary structure where commercial banks create money and central banks preserve its value."" [speech:warsh:2026-08-28:warsh20260828a-htm]
- "Or, as Kay and King put it, the question to ask is, "What is going on here?"" [speech:warsh:2026-08-28:warsh20260828a-htm]
- "Shapiro (2023), "How Much Do Labor Costs Drive Inflation?"" [speech:warsh:2026-08-28:warsh20260828a-htm]
- "FRBSF Economic Letter 2023-13 (Federal Reserve Bank of San Francisco, May 30)." [speech:warsh:2026-08-28:warsh20260828a-htm]

## Each voter's latest policy signal

- **Kevin Warsh** (2026-11-16): 
- **John C. Williams** (2026-11-23): "This conclusion is supported by a wide range of data on labor compensation, as well as the New York Fed’s HPW Labor Market Tightness Index.4 Importantly, survey- and market-based measures show that medium- and longer-term inflation expectations remain well anchored.5 Although the effects of tariffs, geopolitical conflicts, and the AI surge are showing up in prices of certain categories of goods, there is little evidence of these spilling over significantly into broader and more persistent inflation." [speech:williams:2026-11-23:wil261123] "On the other hand, investment demand could accelerate further, leading to stronger growth and putting further upward pressure on inflation, especially if supply can’t keep up." [speech:williams:2026-11-23:wil261123] "While AI risks are two-sided and roughly balanced, the supply-side risks to inflation, such as those related to the conflict in the Middle East and supply chain bottlenecks, are more clearly skewed to the upside." [speech:williams:2026-11-23:wil261123] "There is still work to do to get that done." [speech:williams:2026-11-23:wil261123]
- **Michael S. Barr** (2026-11-18): "If the economy evolves as I currently forecast, I expect it will be appropriate to raise rates further to achieve that goal on behalf of the American people." [speech:barr:2026-11-18:barr20261118a-htm] "Of course, I'll continue to monitor the incoming data, the evolving forecast, and the balance of risks in making that assessment." [speech:barr:2026-11-18:barr20261118a-htm]
- **Michelle W. Bowman** (2026-11-25): "While interest rate risk was discussed, the approach criticized how the bank measured the risk but did not direct the bank to reduce it." [speech:bowman:2026-11-25:bowman20261125a-htm]
- **Philip N. Jefferson** (2026-11-19): "If inflation expectations risk becoming unanchored, a stronger reaction to inflation is warranted." [speech:jefferson:2026-11-19:jefferson20261119a-htm] "If price pressures are contained, it may be prudent to prioritize downside risks to employment." [speech:jefferson:2026-11-19:jefferson20261119a-htm]
- **Neel Kashkari** (2026-07-31): "I dissented against the FOMC’s policy action this week because I preferred to raise the target range for the federal funds rate by 0.25 percentage point." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "The economy today is in a much, much better place than it was then: Unemployment is lower and inflation is much lower." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "But to manage against the risk that high inflation could become entrenched, I would rather tighten policy incrementally as we gather more data on the path of inflation and employment." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "If inflation remains elevated, in my view, a potential series of small policy moves would be better than waiting and eventually concluding that even bolder actions were necessary." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "On the other hand, if inflation durably fades, a strategy of small policy steps would allow the FOMC to slow or pause subsequent adjustments without unnecessary impact on the real economy." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- **Lorie K. Logan** (2026-11-13): "Extended Fedwire operations may further increase banks’ potential liquidity needs on days when the discount window is currently closed." [speech:logan:2026-11-13:lkl261113] "But precisely because the Treasury market is so liquid, market participants often sell Treasuries when they need to raise cash." [speech:logan:2026-11-13:lkl261113] "If too many traders do so simultaneously, they can overwhelm dealers’ capacity to intermediate, as happened in the dash for cash at the onset of the pandemic in 2020." [speech:logan:2026-11-13:lkl261113] "As I discussed in a speech earlier this week, it is necessary to make policy more restrictive, not less.[5] If Treasury market dysfunction emerged now, the FOMC would not have the luxury of using the same asset purchases to accomplish two goals." [speech:logan:2026-11-13:lkl261113]
- **Anna Paulson** (2026-11-19): "All of that helps us deliver price stability and maximum employment." [speech:paulson:2026-11-19:261119-money-marketeers-speech] "In October, markets expected further tightening, so the pause did not leave policy behind where it needed to be." [speech:paulson:2026-11-19:261119-money-marketeers-speech] "That helps deliver price stability and maximum employment." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- **Jerome H. Powell** (2026-05-31): 
- **Christopher J. Waller** (2026-11-20): 
- **Lisa D. Cook** (2026-11-20): "When trade relationships between major economies are altered, other countries must decide how to respond: whether to deepen commercial ties elsewhere, reconfigure supply chains, or wait for greater clarity before committing to new investment." [speech:cook:2026-11-20:cook20261120a-htm] "I preferred to raise the target range another 1/4 percentage point." [speech:cook:2026-11-20:cook20261120a-htm] "Two main reasons informed my decision to dissent." [speech:cook:2026-11-20:cook20261120a-htm]
- **Beth M. Hammack** (2026-11-17): "When we set our policy rate, we influence overnight money market rates and the expected future path of short-term rates." [speech:hammack:2026-11-17:sp-20261117-lessons-from-a-burning-river] "The first role, plumbing, is implementing day-to-day monetary policy to maintain the fed funds rate within the target range set by the FOMC." [speech:hammack:2026-11-17:sp-20261117-lessons-from-a-burning-river] "However, asset purchases can provide additional monetary stimulus when the policy rate is constrained by the effective lower bound." [speech:hammack:2026-11-17:sp-20261117-lessons-from-a-burning-river]

Simulation inputs — quotes are public statements; the simulation's own text is not.
