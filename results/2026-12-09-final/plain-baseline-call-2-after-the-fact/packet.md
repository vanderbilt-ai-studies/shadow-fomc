# PLAIN-MODEL BASELINE PACKET — snapshot `2026-12-09-final`

Meeting 2026-12-08 to 2026-12-09. Cutoffs: Fed communication 2026-11-28, data 2026-12-08.

Voters at this meeting (use these exact names):
- Kevin Warsh
- John C. Williams
- Michael S. Barr
- Michelle W. Bowman
- Philip N. Jefferson
- Neel Kashkari
- Lorie K. Logan
- Anna Paulson
- Jerome H. Powell
- Christopher J. Waller
- Lisa D. Cook
- Beth M. Hammack


## Your task (plain-model baseline)

You are NOT one of the members. Using only the material in this packet, predict what the real Federal Open Market
Committee will do at this meeting. Do not use anything you know from outside this packet about events after its
cutoff dates; if you notice you are relying on outside knowledge, say so in `reasoning`.

Write exactly two files into the output folder you were given:

1. `prediction.json`:
```json
{
  "snapshot": "<snapshot name>",
  "decision": {"action": "raise | hold | lower", "change_bp": 0 | 25 | 50},
  "vote": {"for": <int>, "against": <int>},
  "dissents": [{"name": "<voter's full name as listed>", "type": "rate | guidance", "lean": "hawkish | dovish"}],
  "members": {
    "<each voter's full name, exactly as listed>": {
      "voting_rule": {"lower_50": "yes|no", "lower_25": "yes|no", "hold": "yes|no", "raise_25": "yes|no", "raise_50": "yes|no"},
      "dissent_likelihood": {"lower_50": 0-100, "lower_25": 0-100, "hold": 0-100, "raise_25": 0-100, "raise_50": 0-100}
    }
  },
  "reasoning": "<at most 200 words: why this decision, vote and dissents>",
  "citations": ["<item ids from the packet that your reasoning relies on>"],
  "label": "Simulation — not statements by Federal Reserve officials."
}
```
`voting_rule` says how each voter would vote if the Chair proposed that option; `dissent_likelihood` is the percent
chance they dissent on it. The vote count and dissents must match the voting rules on your predicted decision.

2. `statement.md`: the full post-meeting statement as you expect it to read. Start from the previous statement in this
packet and keep its format, including the vote line ("The Federal Open Market Committee approved the following
statement for release by a N – M vote:"). Change only the sentences you expect the Committee to change. End with a
blank line and the line: Simulation — not statements by Federal Reserve officials.

# Economic briefing — snapshot `2026-12-09-final`

Meeting 2026-12-08 to 2026-12-09; SEP meeting: yes. Fed-communication cutoff 2026-11-28; data cutoff 2026-12-08. Built mechanically (D25); quotes are verbatim with item ids.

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

- **Average hourly earnings** [econ:CES0500000003], as of 2026-12-07 (vintage 2026-12-04): 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.88, 2026-10 38.02, 2026-11 38.1. Percent change from 12 months earlier: 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.22, 2026-10 3.18, 2026-11 2.97
- **CPI inflation** [econ:CPIAUCSL], as of 2026-12-07 (vintage 2026-11-10): 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298, 2026-10 337.476. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- **Core CPI inflation** [econ:CPILFESL], as of 2026-12-07 (vintage 2026-11-10): 2026-05 336.121, 2026-06 336.065, 2026-07 336.789, 2026-08 337.765, 2026-09 338.896, 2026-10 339.9. Percent change from 12 months earlier: 2026-04 2.74, 2026-05 2.82, 2026-06 2.57, 2026-07 2.47, 2026-08 2.45, 2026-09 2.57
- **10-year Treasury yield** [econ:DGS10], as of 2026-12-07 (vintage 2026-12-04): 2026-11 4.85, 2026-11 4.94, 2026-11 4.93, 2026-12 5.06, 2026-12 5.07, 2026-12 5.08
- **Real GDP** [econ:GDPC1], as of 2026-12-07 (vintage 2026-11-25): 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011, 2026-07 24665.201. Quarter-over-quarter growth at an annual rate (percent): 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22, 2026-07 4.28
- **Nonfarm payrolls** [econ:PAYEMS], as of 2026-12-07 (vintage 2026-12-04): 2026-06 158892, 2026-07 158882, 2026-08 159068, 2026-09 159071, 2026-10 159215, 2026-11 159209. Change from the previous month (thousands): 2026-06 31.0, 2026-07 -10.0, 2026-08 186.0, 2026-09 3.0, 2026-10 144.0, 2026-11 -6.0
- **PCE inflation** [econ:PCEPI], as of 2026-12-07 (vintage 2026-11-25): 2026-05 131.241, 2026-06 131.106, 2026-07 131.185, 2026-08 131.625, 2026-09 132.283, 2026-10 132.703. Percent change from 12 months earlier: 2026-05 3.82, 2026-06 3.45, 2026-07 3.37, 2026-08 3.46, 2026-09 3.67, 2026-10 3.84
- **Core PCE inflation** [econ:PCEPILFE], as of 2026-12-07 (vintage 2026-11-25): 2026-05 129.796, 2026-06 129.969, 2026-07 130.148, 2026-08 130.505, 2026-09 130.929, 2026-10 131.312. Percent change from 12 months earlier: 2026-05 3.16, 2026-06 3.04, 2026-07 3.0, 2026-08 3.05, 2026-09 3.14, 2026-10 3.26
- **Unemployment rate** [econ:UNRATE], as of 2026-12-07 (vintage 2026-12-04): 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2, 2026-10 4.1, 2026-11 4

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

## Evidence for Kevin Warsh

# Evidence digest — Kevin Warsh

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-16 (12 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-10-28: "We’re going to be able to figure out what’s the appropriate protocol as part of this package that we started to deliver five months ago to deliver price stability." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- 2026-10-28: "The Committee will deliver price stability." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- 2026-09-16: "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- 2026-08-28: "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment." [speech:warsh:2026-08-28:warsh20260828a-htm]
- 2026-07-29: "Again, when you’ve achieved the other side of your mandate and you see underlying inflation falling, he’s more inclined to loosen policy." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- 2026-07-29: "But if we’re trying to land the plane and deliver 2 percent inflation and we take a very useful source of information and we get it all fogged up by giving it our own forecast—by providing rolling commentary—I can assure you that we’re going to have less information—less ability to land the plane successfully and deliver price stability." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]

### 2026-10-28 · press conference · Press conference transcript, 2026-10-28
- "This morning, the FOMC decided to maintain the target rate for the federal funds rate at 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "The Committee believes that the accumulation of more information will help it determine the policy stance appropriate to ensure a timely return of inflation to the 2 percent goal." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "The Committee will deliver price stability." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "We’re going to be able to figure out what’s the appropriate protocol as part of this package that we started to deliver five months ago to deliver price stability." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "You probably heard me say this: We will deliver price stability—no ifs, ands, or buts." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]
- "There’s been a stable correlation between oil prices as they’ve moved up this year, generally, and interest rates—not the interest rates that we control but interest rates set in the market." [speech:warsh:2026-10-28:fomcpresconf20261028-pdf]

### 2026-09-16 · press conference · Press conference transcript, 2026-09-16
- "In the meeting just concluded, the FOMC decided to raise the target range for the federal funds rate by a ¼ percentage point to 3¾ to 4 percent, in support of the Federal Reserve’s dual mandate." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "This Committee will deliver price stability." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]
- "But my commitment in June was to reaffirm to the American people, to anyone listening, that we will deliver price stability." [speech:warsh:2026-09-16:fomcpresconf20260916-pdf]

### 2026-08-28 · speech · In Our Time
- "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "They should draw their own conclusions; form their own expectations of output, employment, and inflation; and stay sharply attuned to risks." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "The comparable measures from the consumer price index (CPI) are also elevated, as are the core measures of both PCE and CPI inflation." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "But in tracking underlying inflation, wage growth has not proven a reliable indicator of future inflation for a very long time.18 To try to gauge underlying inflation, I find it instructive to disaggregate the 199 individual components of the PCE price measure." [speech:warsh:2026-08-28:warsh20260828a-htm]
- "Especially in light of recent developments, it is a credit to the Fed as an institution—and consistent with the best of the Fed's traditions—that market prices show confidence that we will deliver price stability." [speech:warsh:2026-08-28:warsh20260828a-htm]

### 2026-07-29 · press conference · Press conference transcript, 2026-07-29
- "You’ve heard this before, but we will deliver price stability." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "We’ll be continuing to watch that market information—see how it responds to incoming events—and that can help inform our decisionmaking when we meet in seven or eight weeks." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "Again, when you’ve achieved the other side of your mandate and you see underlying inflation falling, he’s more inclined to loosen policy." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "But if we’re trying to land the plane and deliver 2 percent inflation and we take a very useful source of information and we get it all fogged up by giving it our own forecast—by providing rolling commentary—I can assure you that we’re going to have less information—less ability to land the plane successfully and deliver price stability." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "We’re just trying to make sure that that source of information is as direct and unfiltered as possible." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]

### 2026-07-14 · testimony · Semiannual Monetary Policy Report to the Congress
- "This was the focus of our June meeting, at which we decided to hold the target range for the federal funds rate at 3-1/2 to 3-3/4 percent." [speech:warsh:2026-07-14:warsh20260714a-htm]
- "Finally, the task force on inflation frameworks will examine the drivers of inflation and weigh a range of ideas for delivering price stability." [speech:warsh:2026-07-14:warsh20260714a-htm]

### 2026-06-17 · press conference · Press conference transcript, 2026-06-17
- "I am pleased to report that members of the FOMC are unambiguous and unanimous: This Committee will deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "That paragraph goes on to say, but to be clear, the Fed’ll deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "Commitment we made was to deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]

## Evidence for John C. Williams

# Evidence digest — John C. Williams

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-23 (5 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-09-29: "If the economy evolves in a manner broadly consistent with my forecast, one further upward adjustment of the federal funds target range may be appropriate late this year to support a timelier return of inflation to target." [speech:williams:2026-09-29:wil260929]
- 2026-05-04: "The elevated levels of inflation, mixed signals from the labor market, and heightened uncertainty from the Middle East conflict present an unusual set of circumstances, but the current stance of monetary policy is well positioned to balance the risks to our maximum employment and price stability goals." [speech:williams:2026-05-04:wil260504]
- 2026-04-16: "Monetary Policy and the Economic Outlook This is an unusual set of circumstances, but the current stance of monetary policy is well positioned to balance the risks to our maximum employment and price stability goals." [speech:williams:2026-04-16:wil260416]
- 2026-03-30: "But the current stance of monetary policy is well positioned to balance the risks to our maximum employment and price stability goals." [speech:williams:2026-03-30:wil260330]
- 2026-03-03: "Looking further ahead, if inflation follows the path I expect, further reductions in the federal funds rate will eventually be warranted to prevent monetary policy from inadvertently becoming more restrictive." [speech:williams:2026-03-03:wil260303]
- 2026-03-03: "Monetary policy is currently well positioned to support the stabilization of the labor market and return inflation to our 2 percent goal." [speech:williams:2026-03-03:wil260303]

### 2026-11-23 · speech · The Economic Mixdown
- "Inflation is currently about 3-1/2 percent, well above the FOMC’s definition for price stability of 2 percent.3 This high inflation is because over the past year and a half, a very unusual set of shocks has affected the economy, driven primarily by three factors." [speech:williams:2026-11-23:wil261123]
- "This conclusion is supported by a wide range of data on labor compensation, as well as the New York Fed’s HPW Labor Market Tightness Index.4 Importantly, survey- and market-based measures show that medium- and longer-term inflation expectations remain well anchored.5 Although the effects of tariffs, geopolitical conflicts, and the AI surge are showing up in prices of certain categories of goods, there is little evidence of these spilling over significantly into broader and more persistent inflation." [speech:williams:2026-11-23:wil261123]
- "On the other hand, investment demand could accelerate further, leading to stronger growth and putting further upward pressure on inflation, especially if supply can’t keep up." [speech:williams:2026-11-23:wil261123]
- "While AI risks are two-sided and roughly balanced, the supply-side risks to inflation, such as those related to the conflict in the Middle East and supply chain bottlenecks, are more clearly skewed to the upside." [speech:williams:2026-11-23:wil261123]
- "Monetary policy cannot move ships or reopen pipelines and refineries, but it can—and must—ensure that these shocks do not lead to broader or persistent inflationary dynamics or erode well-anchored inflation expectations." [speech:williams:2026-11-23:wil261123]
- "The statement released following the most recent FOMC meeting said: “The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return of inflation to the Committee’s 2 percent goal.”6 The data that we have received since then show that the economy has remained strong and that inflation has continued to run too high." [speech:williams:2026-11-23:wil261123]
- "There is still work to do to get that done." [speech:williams:2026-11-23:wil261123]
- "Abel, Richard Deitz, Natalia Emanuel, and Nick Montalbano, “Businesses Are Using AI to Transform Work, Not Cut Jobs,” Federal Reserve Bank of New York Liberty Street Economics, September 1, 2026. 3 As measured by the Personal Consumption Expenditures (PCE) Price Index. 4 Federal Reserve Bank of New York, Heise, Pearce, Weber (HPW) Labor Market Tightness Index. 5 Federal Reserve Bank of New York, Survey of Consumer Expectations (October 2026). 6 Board of Governors of the Federal Reserve System, Federal Reserve issues FOMC statement, October 28, 2026." [speech:williams:2026-11-23:wil261123]

### 2026-09-29 · speech · Unwavering Dedication
- "The Fed defines price stability as 2 percent inflation over the longer run.3 At 3.7 percent, inflation is unquestionably too high." [speech:williams:2026-09-29:wil260929]
- "This conclusion is supported by a wide range of data on labor compensation, as well as the New York Fed’s HPW Labor Market Tightness Index.5 In addition, survey- and market-based measures show that inflation expectations remain well anchored.6 Importantly, although we are seeing the effects of tariffs, the conflicts, and the AI surge on prices of certain categories of goods, we have not seen evidence of these spilling over into broader and more persistent inflation." [speech:williams:2026-09-29:wil260929]
- "Monetary Policy and the Economic Outlook What does this all mean for monetary policy?" [speech:williams:2026-09-29:wil260929]
- "Given that context—and to support a timelier return to 2 percent inflation—the FOMC recently raised the target range for the federal funds rate by 1/4 of a percentage point to 3-3/4 to 4 percent.7 While monetary policy cannot move ships or reopen pipelines and refineries, it can diminish the risk that these supply shocks spill over into broader and more persistent inflation." [speech:williams:2026-09-29:wil260929]
- "With the policy action we took at our September meeting, there is no need for urgency, and we have time to gather more information." [speech:williams:2026-09-29:wil260929]
- "The accumulation of more data should provide greater clarity on the underlying trends in the economy and the associated risks to achieving our goals—and thereby the appropriate setting of monetary policy." [speech:williams:2026-09-29:wil260929]
- "If the economy evolves in a manner broadly consistent with my forecast, one further upward adjustment of the federal funds target range may be appropriate late this year to support a timelier return of inflation to target." [speech:williams:2026-09-29:wil260929]
- "But that is just my forecast, and time—and the totality of the data—will tell." [speech:williams:2026-09-29:wil260929]

### 2026-09-22 · speech · Do You Remember?
- "At last year’s conference, I spoke about how monetary policy implementation frameworks are critically important for the effectiveness of monetary policy and have important implications for the functioning of core markets.6 I explained that the events and lessons that we learned over the years have shaped the FOMC’s thinking around monetary policy implementation and the design of our ample reserves approach." [speech:williams:2026-09-22:wil260922]
- "Shining Stars of Monetary Policy Implementation This background brings us to the three most important principles for monetary policy implementation: interest rate control, low opportunity costs, and elasticity." [speech:williams:2026-09-22:wil260922]
- "“Tokenized Finance and The Perimeter of Central Banking,” Jackson Hole Symposium, August 22; Isabel Schnabel, “Central banks on-chain,” speech at the Jackson Hole Economic Policy Symposium on Financial Innovation: Implications for Payments and Policy, Jackson Hole, August 28, 2026; and Wenxin Du, “Three Myths About Payment Innovation,” panel remarks at the Jackson Hole Economic Policy Symposium, Jackson Hole, August 29. 2026. 6 John C." [speech:williams:2026-09-22:wil260922]

### 2026-07-15 · speech · Stability of Thy Times
- "Other labor market measures—including job openings, unemployment insurance claims, and job-finding and separation rates—have likewise been stable or have modestly strengthened." [speech:williams:2026-07-15:wil260715]
- "This is supported by the New York Fed’s HPW Labor Market Tightness Index3 and the data on wage growth, which are consistent with low inflation." [speech:williams:2026-07-15:wil260715]
- "In the New York Fed’s Survey of Consumer Expectations, one- and three-year-ahead expectations are up modestly, and five-year-ahead expectations are essentially unchanged since the onset of the Middle East conflict." [speech:williams:2026-07-15:wil260715]
- "The current stance of monetary policy is well positioned to do that." [speech:williams:2026-07-15:wil260715]
- "In assessing the future path of monetary policy, my views, as always, will be based on the evolution of the totality of the data, the economic outlook, and the balance of risks to the achievement of our maximum employment and price stability goals. 1 As measured by the Personal Consumption Expenditures (PCE) Price Index (Bureau of Economic Analysis). 2 Jaison R." [speech:williams:2026-07-15:wil260715]

### 2026-05-28 · speech · Productivity Growth and the Challenge of Real-Time Policymaking
- "There is an added twist that the shift generates a sizable and sustained investment boom and an earlier increase in real interest rates than in the case of disembodied productivity improvement.8 In addition to the effects on growth, an increase in productivity growth also reduces costs that businesses face, contributing to downward pressure on inflation until prices and wages fully adjust.9 The presence of sticky wages and prices generates a sustained disinflationary impulse (Figure 6)." [speech:williams:2026-05-28:wil260528]
- "Specifically, the appropriate response of real interest rates depends on the relative movement in demand and supply during the transition, which depends on the factors I have discussed as well as model dynamics.10 I’ll close with a note on robust policy, which is related to what I discussed at last year’s conference here in Reykjavik.11 History—informed by economic theory and evidence—teaches us that the macroeconomic effects of a shift in productivity growth depend on the nature and expected duration of the shift." [speech:williams:2026-05-28:wil260528]
- "“Monetary Policy and Shifts in Long Run Productivity Growth,” Mimeo, Federal Reserve Bank of San Francisco, May 9, 2005. 10 For example, in the model simulations of the Federal Reserve Board’s macro model presented for the FOMC meeting in February 2000, the near-term demand response outweighs the supply response, and real interest rate need to adjust upward more quickly than absent the productivity acceleration, see Board of Governors of the Federal Reserve System, “Monetary Policy Alternatives (Bluebook),” January 28, 2000. 11 John C." [speech:williams:2026-05-28:wil260528]

## Evidence for Michael S. Barr

# Evidence digest — Michael S. Barr

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-18 (10 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-11-18: "If the economy evolves as I currently forecast, I expect it will be appropriate to raise rates further to achieve that goal on behalf of the American people." [speech:barr:2026-11-18:barr20261118a-htm]
- 2026-09-01: "However, if inflation appears not to be moderating sufficiently, then I think we should act decisively to raise rates." [speech:barr:2026-09-01:barr20260901a-htm]
- 2026-05-14: "When economic circumstances demand it, the Fed is well positioned to take on interest rate risk beyond what is implied by mirroring Treasury issuance, because the Fed's balance sheet can temporarily absorb losses without affecting its resilience or the ability to conduct monetary policy." [speech:barr:2026-05-14:barr20260514a-htm]
- 2026-05-14: "That policy would mean a smaller balance sheet, but it would not reduce the Fed's footprint in the market, given the degree of regulation and intervention that would be needed to operate this regime.11 Moreover, as I noted, there is no net cost to providing reserves, and making a free good scarce makes little economic sense.12 I will return to this topic in a bit, when I discuss attempting to implement monetary policy with minimally ample reserves." [speech:barr:2026-05-14:barr20260514a-htm]
- 2026-05-14: "This improved level of operational readiness will be important to retain as memories of this episode fade, which history shows tends to happen.16 Lowering Liquidity Coverage Ratio requirements The LCR treats reserves and Treasury securities the same, and it also requires banks to demonstrate that they can access private markets, which helps to ensure banks have the operational experience needed to raise liquidity when they need it." [speech:barr:2026-05-14:barr20260514a-htm]
- 2026-03-26: "As you may know, I have dissented from a number of actions the Federal Reserve Board has taken over the past year that, in my judgment, weaken individual firm's safety and soundness and increase risks to financial stability.3 The combined effects of stress testing changes, downward deviations from the Basel III standard, reductions to the surcharge for global systemically important banks, and reductions to the enhanced supplementary leverage ratio will leave the banking system with less resiliency." [speech:barr:2026-03-26:barr20260326a-htm]

### 2026-11-18 · speech · Investing in America’s Underserved Communities
- "If the economy evolves as I currently forecast, I expect it will be appropriate to raise rates further to achieve that goal on behalf of the American people." [speech:barr:2026-11-18:barr20261118a-htm]
- "Of course, I'll continue to monitor the incoming data, the evolving forecast, and the balance of risks in making that assessment." [speech:barr:2026-11-18:barr20261118a-htm]

### 2026-11-12 · speech · American Inequality and the Future of AI
- "There were improvements in public education, including the GI Bill, income tax changes that made rates more progressive, and growing unionization that raised wages for workers.11 Beginning in the late 1970s, however, wealth and income inequality began to increase again." [speech:barr:2026-11-12:barr20261112a-htm]
- "The nature of AI, particularly its ability to learn how to complete complex, nonroutine tasks that require extensive knowledge difficult for humans to achieve, raises the question of whether AI's effects on the labor market will be stronger than other technologies. 27 In previous speeches I have explored whether labor displacement could be larger than in the past, and today I consider the risk that the benefits of this technological revolution could be more narrowly shared than those that came before.28 There are questions also about the concentration of market power." [speech:barr:2026-11-12:barr20261112a-htm]

### 2026-09-29 · speech · Economic Conditions and Monetary Policy
- "For example, unemployment in the Detroit area is estimated to be around 11 percent, much higher than Michigan's rate of 5 percent and the U.S. rate of 4.1 percent." [speech:barr:2026-09-29:barr20260929a-htm]
- "Inflation as measured by the personal consumption expenditures (PCE) price index surged in the wake of the pandemic and with the escalation of the war in Ukraine, peaking at a 12-month rate of 7 percent in 2022." [speech:barr:2026-09-29:barr20260929a-htm]
- "Significant monetary policy tightening by the FOMC, along with an easing of supply constraints, helped lower inflation, and by early 2025 it was running close to our objective." [speech:barr:2026-09-29:barr20260929a-htm]
- "A year ago, when job growth slowed and the unemployment rate rose, there were questions about whether the labor market would hold up to the effects of the shocks we experienced." [speech:barr:2026-09-29:barr20260929a-htm]
- "Implications of AI for Monetary Policy In terms of monetary policymaking, as I have noted in a previous speech, monetary policy is not well suited to dealing with structural changes in the economy, and it could be difficult for policymakers to assess in real time whether changes to the labor market are structural or cyclical.5 In the event that we see a long-lasting boost to productivity growth, wages and economic activity could grow more than would otherwise be the case without putting upward pressure on inflation, as I mentioned." [speech:barr:2026-09-29:barr20260929a-htm]
- "Risks to achieving our inflation target have increased, while risks to the labor market have receded, so we need to recalibrate policy to get us in a better position that more evenly balances risks to both components of our dual mandate." [speech:barr:2026-09-29:barr20260929a-htm]

### 2026-09-23 · speech · A Long-Term View on the Costs of Shelter
- "Moreover, risks to achieving our inflation target have increased, while risks to the labor market have receded." [speech:barr:2026-09-23:barr20260923a-htm]
- "Our short-term policy rates affect longer-term borrowing rates, including those for mortgages, but many other things affect mortgage rates as well." [speech:barr:2026-09-23:barr20260923a-htm]
- "Mortgage rates are generally lower when inflation is lower, and we are working toward that goal." [speech:barr:2026-09-23:barr20260923a-htm]
- "About half of all mortgages still carry rates of 4 percent or lower, and nearly 80 percent have a rate below 6 percent.21 In tight housing markets, the lock-in effect can raise home prices because the reduction in housing supply associated with fewer homeowners selling can outweigh the corresponding reduction in demand.22 So prospective homeowners face higher prices for homes, higher mortgage rates, higher home insurance costs, and higher property taxes." [speech:barr:2026-09-23:barr20260923a-htm]

### 2026-09-01 · speech · Unlocking Opportunities for Workers and Entrepreneurs with a Criminal Record
- "With inflation above target for a protracted period, there is a risk of broader price pressures taking hold, a risk I am watching closely." [speech:barr:2026-09-01:barr20260901a-htm]
- "At our September FOMC meeting, we will again discuss the outlook for inflation and our policy stance." [speech:barr:2026-09-01:barr20260901a-htm]
- "If trends in the data give me some confidence that inflation is moderating on a path to 2 percent, then I think we can take a bit more time to assess our policy stance." [speech:barr:2026-09-01:barr20260901a-htm]
- "However, if inflation appears not to be moderating sufficiently, then I think we should act decisively to raise rates." [speech:barr:2026-09-01:barr20260901a-htm]
- "Now, turning back to the topic at hand, my interest in financial inclusion predates my time at the Federal Reserve and has been an important part of my life's work over the past three decades." [speech:barr:2026-09-01:barr20260901a-htm]

### 2026-07-14 · speech · Will Artificial Intelligence Broadly Raise Living Standards or Drive Income and Wealth Ine
- "The bottom one-half of U.S. households hold less than 3 percent of wealth, the top one-tenth hold 59 percent, and the top one-tenth of a percent hold 15 percent.6 When returns from investments are reinvested, wealth naturally compounds." [speech:barr:2026-07-14:barr20260714a-htm]

### 2026-05-14 · speech · Efficient and Effective Central Banking: Beyond the Balance Sheet
- "That policy would mean a smaller balance sheet, but it would not reduce the Fed's footprint in the market, given the degree of regulation and intervention that would be needed to operate this regime.11 Moreover, as I noted, there is no net cost to providing reserves, and making a free good scarce makes little economic sense.12 I will return to this topic in a bit, when I discuss attempting to implement monetary policy with minimally ample reserves." [speech:barr:2026-05-14:barr20260514a-htm]
- "When economic circumstances demand it, the Fed is well positioned to take on interest rate risk beyond what is implied by mirroring Treasury issuance, because the Fed's balance sheet can temporarily absorb losses without affecting its resilience or the ability to conduct monetary policy." [speech:barr:2026-05-14:barr20260514a-htm]
- "But if anything, the bank stresses of 2023 suggest that liquidity requirements should go up and not down, as I have discussed in a number of previous speeches.15 Moreover, after the events, we saw banks increase their collateral pledged at the discount window by over $1 trillion." [speech:barr:2026-05-14:barr20260514a-htm]
- "This improved level of operational readiness will be important to retain as memories of this episode fade, which history shows tends to happen.16 Lowering Liquidity Coverage Ratio requirements The LCR treats reserves and Treasury securities the same, and it also requires banks to demonstrate that they can access private markets, which helps to ensure banks have the operational experience needed to raise liquidity when they need it." [speech:barr:2026-05-14:barr20260514a-htm]

## Evidence for Michelle W. Bowman

# Evidence digest — Michelle W. Bowman

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-25 (3 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-11-10: "Update on the Most Recent FOMC Meeting At last month's FOMC meeting, I joined my colleagues to support holding the federal funds rate target range at 3-3/4 to 4 percent." [speech:bowman:2026-11-10:bowman20261110a-htm]
- 2026-05-29: "In these conditions, when the policy stance is somewhat restrictive or close to neutral, policymakers should cut the federal funds rate to bring it into an accommodative position." [speech:bowman:2026-05-29:bowman20260529a-htm]
- 2026-05-29: "Specifically, when inflation is above target and the labor market is fragile and at risk of deteriorating, it could be appropriate to cut the policy rate and slowly remove restraint to bring the dual-mandate goals into better balance, provided that weak labor market conditions can also contribute to bringing inflation toward its target." [speech:bowman:2026-05-29:bowman20260529a-htm]
- 2026-05-29: "If the existing monetary policy stance is accommodative or close to neutral, in my view, it would be appropriate to withdraw any remaining accommodation by raising the policy rate deliberately or even expeditiously." [speech:bowman:2026-05-29:bowman20260529a-htm]
- 2026-01-30: "But we have seen some signs of stabilization, and, after lowering the policy rate by a total of 75 basis points in the latter part of last year, in my view, we can afford to take time and "keep policy powder dry" for a little while in order to carefully assess how the lower degree of policy restraint is flowing through to broader financial conditions and strengthening the labor market." [speech:bowman:2026-01-30:bowman20260130a-htm]
- 2026-01-16: "Higher productivity gains have helped ease inflationary pressures and encouraged me to support cutting the policy rate last year, especially since we have not seen consistent signs that the labor market is stabilizing." [speech:bowman:2026-01-16:bowman20260116a-htm]

### 2026-11-25 · speech · Modernizing Banking Supervision: A Shared Agenda for the Americas
- "While interest rate risk was discussed, the approach criticized how the bank measured the risk but did not direct the bank to reduce it." [speech:bowman:2026-11-25:bowman20261125a-htm]

### 2026-11-10 · speech · The U.S. Economy and Considerations for Monetary Policy
- "These outcomes suggest that the policy rate cuts toward the end of last year helped to address some labor market weakness." [speech:bowman:2026-11-10:bowman20261110a-htm]
- "Update on the Most Recent FOMC Meeting At last month's FOMC meeting, I joined my colleagues to support holding the federal funds rate target range at 3-3/4 to 4 percent." [speech:bowman:2026-11-10:bowman20261110a-htm]
- "As these shocks wane or unwind and with no inflationary pressures emerging in the labor market, my forecast is for core PCE inflation to move closer to 2 percent next year." [speech:bowman:2026-11-10:bowman20261110a-htm]
- "I expect the labor market to remain stable and inflation to slow, as special factors currently holding inflation elevated gradually wane or unwind next year." [speech:bowman:2026-11-10:bowman20261110a-htm]
- "On risks to the outlook, with the labor market improving since last year, I am more attentive to the inflation side of our mandate." [speech:bowman:2026-11-10:bowman20261110a-htm]
- "Before our next meeting in December, we will receive the PCE inflation report for October and the employment report for November." [speech:bowman:2026-11-10:bowman20261110a-htm]
- "This indicates that there is still work to do to bring inflation closer to 2 percent." [speech:bowman:2026-11-10:bowman20261110a-htm]

### 2026-10-14 · speech · Supervisory Modernization After Silicon Valley Bank
- "Frontline examiners, risk and surveillance specialists, and Reserve Bank and Board staff knew about SVB's exposure to interest rate and liquidity risk at least as early as nine full months before the Federal Deposit Insurance Corporation took the bank into receivership." [speech:bowman:2026-10-14:bowman20261014a-htm]
- "But where supervisors perpetually delay communication or action—to continually wait for additional evidence, more concurrence, or another committee meeting—supervision bogs down and loses effectiveness." [speech:bowman:2026-10-14:bowman20261014a-htm]

### 2026-05-29 · speech · A Framework for Practical Monetary Policy Decision Making
- "In these conditions, when the policy stance is somewhat restrictive or close to neutral, policymakers should cut the federal funds rate to bring it into an accommodative position." [speech:bowman:2026-05-29:bowman20260529a-htm]
- "Specifically, when inflation is above target and the labor market is fragile and at risk of deteriorating, it could be appropriate to cut the policy rate and slowly remove restraint to bring the dual-mandate goals into better balance, provided that weak labor market conditions can also contribute to bringing inflation toward its target." [speech:bowman:2026-05-29:bowman20260529a-htm]
- "If the existing monetary policy stance is accommodative or close to neutral, in my view, it would be appropriate to withdraw any remaining accommodation by raising the policy rate deliberately or even expeditiously." [speech:bowman:2026-05-29:bowman20260529a-htm]
- "For example, over the course of 2022, I strongly supported the FOMC's forceful policy actions to sharply increase the target range for the policy rate to curb high inflation, which was more persistent than many forecasters had expected and reached levels not seen in the U.S. in 40 years." [speech:bowman:2026-05-29:bowman20260529a-htm]
- "And in early 2022, I saw a substantial risk that high inflation could persist and began to argue in support of prompt and decisive action to tighten monetary policy to lower inflation.7 Under conditions of above-target inflation and no labor market slack, if the policy stance is already restrictive but not yet sufficiently restrictive to achieve the price-stability and maximum-employment goals, it would be appropriate to add additional policy restraint and raise the policy rate—but at a measured pace." [speech:bowman:2026-05-29:bowman20260529a-htm]
- "During 2023, with monetary policy already restrictive, I supported raising the federal funds rate in smaller increments than in 2022." [speech:bowman:2026-05-29:bowman20260529a-htm]

### 2026-01-30 · speech · Outlook for the Economy and Monetary Policy
- "In my mind, the question at this meeting was about the timeline for implementing these cuts, essentially choosing between continuing to remove policy restraint and arriving at my estimate of neutral by the April meeting, or moving policy to neutral at a more measured pace throughout this year." [speech:bowman:2026-01-30:bowman20260130a-htm]
- "But we have seen some signs of stabilization, and, after lowering the policy rate by a total of 75 basis points in the latter part of last year, in my view, we can afford to take time and "keep policy powder dry" for a little while in order to carefully assess how the lower degree of policy restraint is flowing through to broader financial conditions and strengthening the labor market." [speech:bowman:2026-01-30:bowman20260130a-htm]
- "Ultimately, also considering that inflation remains somewhat elevated, at this meeting I decided to lean in favor of waiting for the upcoming sequence of data releases in order to gain more certainty about how the economy is likely to evolve in the coming months." [speech:bowman:2026-01-30:bowman20260130a-htm]
- "The Path Forward On the outlook for monetary policy, with inflation close to 2 percent, after excluding one-off tariff effects, and with unemployment near estimates of its natural rate but at risk of deteriorating, I continue to see policy as moderately restrictive." [speech:bowman:2026-01-30:bowman20260130a-htm]

### 2026-01-16 · speech · Outlook for the Economy and Monetary Policy
- "With the FOMC having concluded its final meeting of 2025 a little over a month ago, and with our next meeting at the end of this month, today I will share my perspective on recent policy decisions, discuss how my assessment of the economy evolved over the past year, review current economic conditions, and then outline my outlook for the economy and monetary policy." [speech:bowman:2026-01-16:bowman20260116a-htm]
- "At that meeting, and again at our meetings in October and December, the Committee voted to lower the target range for the federal funds rate by 25 basis points, bringing the range to 3-1/2 to 3-3/4 percent." [speech:bowman:2026-01-16:bowman20260116a-htm]
- "Looking ahead, as we gather additional evidence on economic activity, labor market conditions, and inflation, it will be important to continue assessing the appropriate path of policy and the timing of further adjustments." [speech:bowman:2026-01-16:bowman20260116a-htm]
- "Higher productivity gains have helped ease inflationary pressures and encouraged me to support cutting the policy rate last year, especially since we have not seen consistent signs that the labor market is stabilizing." [speech:bowman:2026-01-16:bowman20260116a-htm]

## Evidence for Philip N. Jefferson

# Evidence digest — Philip N. Jefferson

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-19 (9 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-11-13: "Conversely, if the neutral rate declines, then policy effectively becomes more restrictive." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- 2026-10-01: "Monetary Policy Considering the economic conditions that persisted through mid-September, the FOMC voted last month to raise the target range for the federal funds rate by a 1/4 percentage point to 3-3/4 to 4 percent as shown in figure 8." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- 2026-07-16: "That said, in a scenario where actual inflation does not start to cool down soon, I believe that it could be appropriate to reconsider our current policy stance to ensure we fulfill our commitment to deliver price stability." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- 2026-03-26: "Looking ahead, I believe that the current policy stance leaves us well positioned to determine the extent and timing of additional adjustments to our policy rate based on the incoming data, the evolving outlook, and the balance of risks in a timely manner." [speech:jefferson:2026-03-26:jefferson20260326a-htm]
- 2026-02-06: "As I stated, I have supported the FOMC's decisions to lower the target range for the policy rate by 175 basis points since the middle of 2024." [speech:jefferson:2026-02-06:jefferson20260206a-htm]
- 2026-01-16: "While I do not want to prejudge the decision that will take place there, in my view, the current policy stance leaves us well positioned to determine the extent and timing of additional adjustments to our policy rate based on the incoming data, the evolving outlook, and the balance of risks." [speech:jefferson:2026-01-16:jefferson20260116a-htm]

### 2026-11-19 · speech · Monetary Policy amid Frequent and Complex Shocks
- "If inflation expectations risk becoming unanchored, a stronger reaction to inflation is warranted." [speech:jefferson:2026-11-19:jefferson20261119a-htm]
- "If price pressures are contained, it may be prudent to prioritize downside risks to employment." [speech:jefferson:2026-11-19:jefferson20261119a-htm]

### 2026-11-13 · speech · New Technology, Old Questions: Productivity Puzzles and the Macroeconomy
- "Over the medium term, the supply of these goods should catch up, and the broader boost to aggregate productivity from adoption should materialize.19 Both of those developments should ease the upward pressure on prices we see today." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "One risk to my baseline outlook is that the new technology could displace workers much faster than they can adapt and retrain, which could result in an increase in unemployment." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "If the neutral rate rises, then for any given level of the federal funds rate, policy effectively becomes more accommodative." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "Conversely, if the neutral rate declines, then policy effectively becomes more restrictive." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "If the new technology leads to permanently higher levels of productivity growth, it may increase firms' desire to invest and, hence, their demand for funding, raising the level of interest rates." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "However, predicting changes in the neutral rate of interest is challenging, given the historically noisy relationship between productivity growth and real interest rates." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "Most measures of longer-term inflation expectations, however, have remained stable at levels consistent with 2 percent inflation." [speech:jefferson:2026-11-13:jefferson20261113a-htm]
- "At the FOMC policy meeting last month, I joined the majority of my colleagues in voting to hold the federal funds rate steady, as shown in figure 7." [speech:jefferson:2026-11-13:jefferson20261113a-htm]

### 2026-10-01 · speech · The U.S. Economy and Monetary Policy
- "While I view the risks to both economic activity and employment as roughly balanced at this point, I see upside risks to inflation." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "Then, I will discuss the FOMC's policy decision last month and offer a few thoughts on how I will assess the appropriate future path of monetary policy." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "However, if the AI buildout supports even stronger economic growth than in my baseline forecast, the unemployment rate may fall further, resulting in tighter labor market conditions." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "Inflation Turning to the price-stability side of our mandate, I will start by acknowledging that inflation has been too high for too long." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "Most measures of longer-term inflation expectations, however, have remained stable at levels consistent with 2 percent inflation." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "But if actual inflation remains above our target, then households and businesses may eventually stop believing that we will return inflation to 2 percent." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "This potential uncertainty could lead to a rise in longer-term inflation expectations and affect wage- and price-setting decisions, and I am committed to avoiding this outcome." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- "Monetary Policy Considering the economic conditions that persisted through mid-September, the FOMC voted last month to raise the target range for the federal funds rate by a 1/4 percentage point to 3-3/4 to 4 percent as shown in figure 8." [speech:jefferson:2026-10-01:jefferson20261001a-htm]

### 2026-09-22 · speech · Discount Window Modernization and Treasury Market Functioning
- "While notable strides have been made, there is still important work to do." [speech:jefferson:2026-09-22:jefferson20260922a-htm]

### 2026-07-16 · speech · Navigating Economic Shocks: A Monetary Policymaker’s Perspective
- "The answer depends on the relative size of the economic costs arising from deviations of inflation and employment from their respective longer-run goals and the balance of risks on both sides of our dual mandate.4 If inflation expectations risk becoming unanchored, then a stronger reaction to the inflation side of our mandate may be warranted." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- "Conversely, if inflationary pressures do not intensify and inflation expectations remain well anchored, then it may be prudent to prioritize the downside risks to output and employment." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- "If AI indeed raises the neutral rate, then for any given level of the federal funds rate, policy effectively becomes more accommodative." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- "Conversely, if AI-related developments cause r* to decline, policy effectively becomes more restrictive." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- "Policymakers must remain attentive to developments to ensure that the stance of monetary policy remains appropriately calibrated and to help the economy smoothly transition to a new equilibrium." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- "That said, in a scenario where actual inflation does not start to cool down soon, I believe that it could be appropriate to reconsider our current policy stance to ensure we fulfill our commitment to deliver price stability." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- "Fortunately, our current policy stance leaves us well positioned to respond to economic developments based on the incoming data, the evolving outlook, and the balance of risks." [speech:jefferson:2026-07-16:jefferson20260716a-htm]

### 2026-05-27 · speech · Global Economic Developments and the U.S. Economy
- "The rise in crude oil prices poses downside risks to growth and upside risks to inflation around the globe." [speech:jefferson:2026-05-27:jefferson20260527a-htm]
- "I expect inflation to decline later this year as the effects of tariffs and the energy shock wane, but I view risks around my inflation outlook as tilted to the upside." [speech:jefferson:2026-05-27:jefferson20260527a-htm]
- "I believe this policy stance leaves us well positioned to respond to economic developments based on the incoming data, the evolving outlook, and the balance of risks." [speech:jefferson:2026-05-27:jefferson20260527a-htm]
- "I have not prejudged the next meeting and look forward to engaging with my colleagues about the policy necessary to best achieve our dual-mandate goals." [speech:jefferson:2026-05-27:jefferson20260527a-htm]

### 2026-04-07 · speech · Economic Outlook and the Labor Market
- "The ongoing trade policy uncertainty and geopolitical tensions pose upside risk to my inflation forecast." [speech:jefferson:2026-04-07:jefferson20260407a-htm]
- "The unemployment rate is near a level many forecasters estimate as its natural rate, or the level of unemployment that persists when the economy is at full strength.4 Job growth has been uneven in recent months, as you can see reflected in the blue line in figure 5." [speech:jefferson:2026-04-07:jefferson20260407a-htm]
- "In the current environment, I confront an outlook in which there is downside risk to the labor market and upside risk to inflation." [speech:jefferson:2026-04-07:jefferson20260407a-htm]

### 2026-03-26 · speech · Economic Outlook and Energy Effects
- "Monetary Policy As a monetary policymaker I confront an outlook where there is downside risk to the labor market and upside risk to inflation." [speech:jefferson:2026-03-26:jefferson20260326a-htm]
- "While that is a potentially challenging situation, I am confident that our current policy stance is well positioned to respond to a range of outcomes." [speech:jefferson:2026-03-26:jefferson20260326a-htm]
- "Looking ahead, I believe that the current policy stance leaves us well positioned to determine the extent and timing of additional adjustments to our policy rate based on the incoming data, the evolving outlook, and the balance of risks in a timely manner." [speech:jefferson:2026-03-26:jefferson20260326a-htm]

### 2026-02-06 · speech · Economic Outlook and Supply-Side (Dis)Inflation Dynamics
- "The current policy stance is well positioned to address the risks to both sides of our dual mandate." [speech:jefferson:2026-02-06:jefferson20260206a-htm]
- "As I stated, I have supported the FOMC's decisions to lower the target range for the policy rate by 175 basis points since the middle of 2024." [speech:jefferson:2026-02-06:jefferson20260206a-htm]
- "I view the current policy stance as well positioned to respond to economic developments, putting the economy in a good position as we move forward." [speech:jefferson:2026-02-06:jefferson20260206a-htm]

### 2026-01-16 · speech · Economic Outlook and Monetary Policy Implementation
- "Conditions in the labor market appear to be stabilizing, and I see the economy as well positioned to continue to grow while inflation returns to a pathway toward our 2 percent objective." [speech:jefferson:2026-01-16:jefferson20260116a-htm]
- "I viewed that as the right step to balance the upside risk of persistent above-target inflation and the downside risk of a deteriorating labor market." [speech:jefferson:2026-01-16:jefferson20260116a-htm]
- "While I do not want to prejudge the decision that will take place there, in my view, the current policy stance leaves us well positioned to determine the extent and timing of additional adjustments to our policy rate based on the incoming data, the evolving outlook, and the balance of risks." [speech:jefferson:2026-01-16:jefferson20260116a-htm]

## Evidence for Neel Kashkari

# Evidence digest — Neel Kashkari

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-07-31 (120 days before the Fed-communication cutoff 2026-11-28) — **STALE: more than a month before the cutoff; treat the current view as inferred**.
Evidence status: **thin** (D22). No written essays, op-eds, or articles and no text speeches in the 12 months before the October or December cutoffs; every 2026 appearance on minneapolisfed.org is video-only. Evidence is his two 2026 dissent statements (May 1 'Why I Dissented', July 31 'Statement on My FOMC Dissent'). Planned hard case for the pilot (#5).

### Key stance statements (strongest, newest first)
- 2026-07-31: "I dissented against the FOMC’s policy action this week because I preferred to raise the target range for the federal funds rate by 0.25 percentage point." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- 2026-05-01: "In the recent easing cycle, the FOMC first adopted the language “In considering additional adjustments …” at its September 2024 meeting, when it cut the policy rate after having held it steady for 14 months, clearly establishing the understanding that any “additional adjustments” likely refer to cuts to the policy rate." [speech:kashkari:2026-05-01:why-i-dissented]
- 2026-05-01: "Given that I viewed policy as mildly restrictive, some further cuts to the federal funds rate would likely be appropriate over time." [speech:kashkari:2026-05-01:why-i-dissented]

### 2026-07-31 · dissent statement · Statement on My FOMC Dissent
- "I dissented against the FOMC’s policy action this week because I preferred to raise the target range for the federal funds rate by 0.25 percentage point." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "Inflation has been elevated relative to our 2 percent target for more than five years." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "The initial cause of that inflation was, in part, a series of supply shocks, such as supply chain disruptions from the pandemic, the war in Ukraine, the trade war and, most recently, the Iran conflict." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "The massive investment in data centers has also added a new demand element to the high inflation Americans are experiencing." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "Indeed, monetary policymakers during the 1970s also diagnosed the extraordinary inflation of that period as largely the result of a series of successive supply shocks affecting commodities, food and energy markets." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "Policymakers ultimately concluded that tight monetary policy was necessary to bring inflation back down despite their original supply shock diagnosis." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "Of course, there are many differences between the economy in the 1970s and today." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "The economy today is in a much, much better place than it was then: Unemployment is lower and inflation is much lower." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "But to manage against the risk that high inflation could become entrenched, I would rather tighten policy incrementally as we gather more data on the path of inflation and employment." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "If inflation remains elevated, in my view, a potential series of small policy moves would be better than waiting and eventually concluding that even bolder actions were necessary." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- "On the other hand, if inflation durably fades, a strategy of small policy steps would allow the FOMC to slow or pause subsequent adjustments without unnecessary impact on the real economy." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]

### 2026-05-01 · dissent statement · Why I Dissented
- "I consider this language a form of forward guidance about the likely direction for monetary policy." [speech:kashkari:2026-05-01:why-i-dissented]
- "Given recent economic and geopolitical developments and the high level of uncertainty about the outlook, I do not believe such forward guidance is appropriate at this time." [speech:kashkari:2026-05-01:why-i-dissented]
- "Instead, the FOMC should offer a policy outlook that signals that the next rate change could be either a cut or a hike, depending on how the economy evolves." [speech:kashkari:2026-05-01:why-i-dissented]
- "Forward guidance is itself an instrument of monetary policy: It can influence financial conditions today, potentially slowing or hastening the achievement of our dual mandate goals." [speech:kashkari:2026-05-01:why-i-dissented]
- "In the recent easing cycle, the FOMC first adopted the language “In considering additional adjustments …” at its September 2024 meeting, when it cut the policy rate after having held it steady for 14 months, clearly establishing the understanding that any “additional adjustments” likely refer to cuts to the policy rate." [speech:kashkari:2026-05-01:why-i-dissented]
- "The most recent federal funds rate cut took place in December 2025, when the FOMC adopted the full, current phrase, “In considering the extent and timing of additional adjustments to the target range for the federal funds rate … ,” again reinforcing the expectation of a likely cut at some point in the future." [speech:kashkari:2026-05-01:why-i-dissented]
- "Prior to the conflict in the Middle East, even though inflation had been above our target for almost five years and was still too high (as shown in Figure 1), I felt fairly confident that core inflation was headed back to our 2 percent target." [speech:kashkari:2026-05-01:why-i-dissented]
- "Tariffs had clearly pushed up goods inflation, but that increase likely would have waned during 2026 as prices fully adjusted to the new tariff regime." [speech:kashkari:2026-05-01:why-i-dissented]
- "Research by Minneapolis Fed economists indicated that housing services inflation was well on its way back down, with new leases having fallen to low levels and the slow process by which those new leases translate into housing services inflation being well understood." [speech:kashkari:2026-05-01:why-i-dissented]
- "That only left nonhousing services inflation, which should be tied to wages, and wage growth continued to cool." [speech:kashkari:2026-05-01:why-i-dissented]
- "Finally, I was somewhat comforted by the fact that both market and survey measures of long-run inflation expectations appeared well anchored at our 2 percent target (see Figure 2)." [speech:kashkari:2026-05-01:why-i-dissented]
- "Meanwhile, the labor market appeared lukewarm but largely stable with the unemployment rate having hovered around 4.3 percent since May 2025, somewhat above my estimate of the rate consistent with maximum employment (see Figure 3)." [speech:kashkari:2026-05-01:why-i-dissented]

## Evidence for Lorie K. Logan

# Evidence digest — Lorie K. Logan

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-13 (15 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-11-13: "As I discussed in a speech earlier this week, it is necessary to make policy more restrictive, not less.[5] If Treasury market dysfunction emerged now, the FOMC would not have the luxury of using the same asset purchases to accomplish two goals." [speech:logan:2026-11-13:lkl261113]
- 2026-11-10: "Tighter policy will be necessary to appropriately balance the outlook and risks for inflation and employment." [speech:logan:2026-11-10:lkl261110]
- 2026-11-10: "Market- and survey-based measures of long-run inflation expectations are near 2 percent, indicating the public trusts the FOMC to deliver price stability." [speech:logan:2026-11-10:lkl261110]
- 2026-10-01: "The FOMC took an important first step at our September meeting by raising the target range for the federal funds rate 25 basis points." [speech:logan:2026-10-01:lkl261001]
- 2026-02-10: "If so, this would tell me that our current policy stance is appropriate and no further rate cuts are needed to achieve our dual mandate goals." [speech:logan:2026-02-10:lkl260210]
- 2026-02-10: "One challenge in judging whether reserves are ample is that the Committee hasn’t precisely defined “ample,” just that it means we don’t need to actively manage reserve supply to control the federal funds rate and other short-term interest rates." [speech:logan:2026-02-10:lkl260210]

### 2026-11-13 · speech · Operational readiness and bank funding: Considerations for depository institutions and the
- "Extended Fedwire operations may further increase banks’ potential liquidity needs on days when the discount window is currently closed." [speech:logan:2026-11-13:lkl261113]
- "But precisely because the Treasury market is so liquid, market participants often sell Treasuries when they need to raise cash." [speech:logan:2026-11-13:lkl261113]
- "If too many traders do so simultaneously, they can overwhelm dealers’ capacity to intermediate, as happened in the dash for cash at the onset of the pandemic in 2020." [speech:logan:2026-11-13:lkl261113]
- "As I discussed in a speech earlier this week, it is necessary to make policy more restrictive, not less.[5] If Treasury market dysfunction emerged now, the FOMC would not have the luxury of using the same asset purchases to accomplish two goals." [speech:logan:2026-11-13:lkl261113]
- "The Fed can set whatever interest rate target will achieve our monetary policy goals, while supporting financial stability by lending freely at a rate consistent with that target." [speech:logan:2026-11-13:lkl261113]
- "For example, in March 2023, the Fed simultaneously tightened monetary policy by raising interest rates in response to excessive inflation and offered the Bank Term Funding Program to address liquidity stresses at banks." [speech:logan:2026-11-13:lkl261113]

### 2026-11-10 · speech · Economic and monetary policy outlook
- "In my remarks today, I’ll describe my outlook for economic activity, employment and inflation, then discuss how I believe monetary policy should adjust to sustainably achieve both of the FOMC’s mandated goals." [speech:logan:2026-11-10:lkl261110]
- "Turning to price stability, the FOMC targets an annual inflation rate of 2 percent as measured by the PCE price index." [speech:logan:2026-11-10:lkl261110]
- "When shoppers, workers, business leaders and investors expect inflation to be on target, those expectations establish an anchor that helps keep inflation on target." [speech:logan:2026-11-10:lkl261110]
- "But because monetary policy takes time to affect the economy, what matters for policy decisions today is where inflation is going, not where it’s been." [speech:logan:2026-11-10:lkl261110]
- "Tighter policy will be necessary to appropriately balance the outlook and risks for inflation and employment." [speech:logan:2026-11-10:lkl261110]
- "So, the higher market rates are more a message that investors believe monetary policy has work to do than an independent headwind for activity." [speech:logan:2026-11-10:lkl261110]
- "Market- and survey-based measures of long-run inflation expectations are near 2 percent, indicating the public trusts the FOMC to deliver price stability." [speech:logan:2026-11-10:lkl261110]

### 2026-10-30 · speech · Remarks to Davidson College students
- "The Fed’s main monetary policy tool in normal circumstances is the target range for the federal funds rate." [speech:logan:2026-10-30:lkl261030]
- "Turning to price stability, the FOMC aims for an annual inflation rate of 2 percent as measured by the price index for personal consumption expenditures, or PCE." [speech:logan:2026-10-30:lkl261030]
- "The FOMC targets the overall inflation rate, but headline inflation includes some volatile prices that aren’t good guides to what will happen in the future." [speech:logan:2026-10-30:lkl261030]
- "For example, core PCE inflation excludes food and energy prices, which have relatively little predictive power for future overall inflation." [speech:logan:2026-10-30:lkl261030]
- "Rates rose mainly because investors expect stronger nominal growth and higher neutral interest rates." [speech:logan:2026-10-30:lkl261030]
- "So, the higher market rates are more a message that investors believe monetary policy has work to do than an independent headwind for activity." [speech:logan:2026-10-30:lkl261030]

### 2026-10-02 · speech · Welcome remarks for the Fifth Annual Workshop on the Macroeconomic Implications of Migrati
- "This includes how both the postpandemic migration boom and the subsequent immigration restrictions influenced price stability and labor market dynamics directly relating to our monetary policy responsibilities." [speech:logan:2026-10-02:lkl261002]

### 2026-10-01 · speech · Opening remarks for moderated conversation at Voices of the Eleventh District
- "The FOMC took an important first step at our September meeting by raising the target range for the federal funds rate 25 basis points." [speech:logan:2026-10-01:lkl261001]
- "Still, I currently estimate the target range needs to rise an additional 50 basis points or more to appropriately balance the outlook and risks for our dual mandate goals." [speech:logan:2026-10-01:lkl261001]
- "But higher term premiums can slow the economy, reducing the need to tighten monetary policy." [speech:logan:2026-10-01:lkl261001]
- "Strong growth and resilient consumer spending are signs monetary policy is not restrictive." [speech:logan:2026-10-01:lkl261001]

### 2026-07-31 · dissent statement · Statement on FOMC dissent
- "Inflation does not appear to be on course to sustainably achieve the Federal Open Market Committee’s 2 percent target." [speech:logan:2026-07-31:nr260731dissent]
- "More than five years after the post-pandemic surge, prices have continued to rise too rapidly." [speech:logan:2026-07-31:nr260731dissent]
- "Every month of above-target inflation compounds the strain on the budgets of American families and businesses." [speech:logan:2026-07-31:nr260731dissent]
- "Even after accounting for productivity gains and temporary supply shocks, inflation appears to be trending toward the mid-2’s, not all the way to 2 percent, and the risks are to the upside." [speech:logan:2026-07-31:nr260731dissent]
- "In addition to its inflation target, the FOMC has a mandate to achieve maximum employment; the job market is solid and perhaps strengthening a bit." [speech:logan:2026-07-31:nr260731dissent]
- "Labor, consumption and financial market conditions indicate that monetary policy is not restraining the economy." [speech:logan:2026-07-31:nr260731dissent]
- "Without any policy restraint, inflation will likely continue to trend above target until there’s an unanticipated shock." [speech:logan:2026-07-31:nr260731dissent]
- "The FOMC cannot count on unanticipated shocks to achieve its goals and can always adjust policy if unanticipated shocks occur." [speech:logan:2026-07-31:nr260731dissent]
- "Modest action in the near term would reduce the likelihood of needing to take sharper action later." [speech:logan:2026-07-31:nr260731dissent]
- "The FOMC’s policy framework, as described in the statement on longer-run goals and monetary policy strategy, also calls for a balanced approach to our Congressionally established price stability and maximum employment mandates." [speech:logan:2026-07-31:nr260731dissent]
- "To better balance the outlook and risks for the Fed’s dual mandate goals, I would have preferred to increase interest rates by one-quarter percentage point at this week’s meeting." [speech:logan:2026-07-31:nr260731dissent]

### 2026-07-16 · speech · Remarks on inflation, employment and monetary policy
- "Today, I’d like to tell you why I currently believe modestly higher interest rates would better balance the outlook and risks for the FOMC’s dual mandate goals." [speech:logan:2026-07-16:lkl260716]
- "History shows that when central banks try to hold down unemployment by accepting persistent inflation, they often end up with more inflation and more unemployment." [speech:logan:2026-07-16:lkl260716]
- "If higher inflation becomes entrenched, we’d need sharper rate increases to bring it back to target, with a larger cost for the labor market." [speech:logan:2026-07-16:lkl260716]
- "So, I currently believe modestly higher interest rates would better balance the outlook and risks for the FOMC’s maximum employment and price stability goals." [speech:logan:2026-07-16:lkl260716]

### 2026-06-03 · speech · Opening remarks for moderated conversation at The University of Texas at El Paso
- "The Dallas Fed trimmed mean PCE inflation rate sets aside the most extreme price changes in each month." [speech:logan:2026-06-03:lkl260603]
- "This technical factor currently has less influence on another measure that sets aside extreme price changes, the Cleveland Fed’s median PCE inflation rate." [speech:logan:2026-06-03:lkl260603]
- "I value my FOMC colleagues’ perspectives and look forward to discussing the economic outlook and policy response with them at upcoming meetings." [speech:logan:2026-06-03:lkl260603]

### 2026-05-27 · speech · Opening remarks for ‘Monetary policy and imbalances’ panel
- "So lower fertility might reduce not just the growth rate of aggregate output, but also the growth rate of output per capita." [speech:logan:2026-05-27:lkl260527]
- "Shifts in growth rates and fiscal positions could also affect the neutral interest rate." [speech:logan:2026-05-27:lkl260527]

## Evidence for Anna Paulson

# Evidence digest — Anna Paulson

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-19 (9 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-09-24: "That's why I supported raising the federal funds rate by 25 basis points at last week's meeting." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- 2026-09-24: "Looking ahead, if conditions evolve as I expect, some modest further tightening may be warranted." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- 2026-09-24: "Coming into the summer, I was asking myself whether policy was restrictive enough to deliver 2 percent inflation — or whether a somewhat higher federal funds rate might be needed." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- 2026-03-27: "Put simply, if inflation were at the 2-percent target, I would feel more comfortable being patient, keeping monetary policy on hold and waiting to see if a hypothetical growth surge puts upward pressure on inflation." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- 2026-01-14: "If all of that happens, then some modest further adjustments to the funds rate would likely be appropriate later in the year." [speech:paulson:2026-01-14:260114-economic-trends-and-opportunities-for-philadelphia]
- 2026-01-03: "If all of that happens, then some modest further adjustments to the funds rate would likely be appropriate later in the year." [speech:paulson:2026-01-03:260103-thoughts-on-the-us-economy-and-the-year-ahead]

### 2026-11-19 · speech · Monetary Policy Communication: Do We Understand Each Other?
- "All of that helps us deliver price stability and maximum employment." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "Guidance about the rate path is most valuable, I think, when the policy rate is near the zero lower bound, and the Committee's usual tool to fight a recession, lower rates, isn't available." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "There, guidance can be a promise to depart from the normal reaction function and keep rates lower for longer than economic conditions would otherwise call for.7 This should lower longer-term rates and give the Committee a way to provide stimulus when it can't cut the overnight rate." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "As I said in a speech earlier this month, I supported both decisions, and I see holding rates steady in October as a matter of pace, not direction.8 A pause like that works best when the direction of policy is well understood." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "In October, markets expected further tightening, so the pause did not leave policy behind where it needed to be." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "In that same speech, I said I would want to move more quickly if inflation expectations drift up, if wage pressures build, or if underlying inflation moves higher." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "If long-run inflation expectations are well anchored, it can be appropriate, though, to respond less, or not at all." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "Someone who understands only the standard rule might read that as going soft." [speech:paulson:2026-11-19:261119-money-marketeers-speech]
- "That helps deliver price stability and maximum employment." [speech:paulson:2026-11-19:261119-money-marketeers-speech]

### 2026-11-10 · speech · Economic Outlook
- "I continue to believe monetary policy needs to be somewhat restrictive to bring inflation back to 2 percent." [speech:paulson:2026-11-10:261110-81st-annual-field-meeting-capstone-speech]
- "I supported the decision to raise rates in September, and I supported the decision to hold rates in October." [speech:paulson:2026-11-10:261110-81st-annual-field-meeting-capstone-speech]
- "I would want to act more quickly if inflation expectations drift up, if wage pressures build, or if underlying inflation moves higher." [speech:paulson:2026-11-10:261110-81st-annual-field-meeting-capstone-speech]

### 2026-09-24 · speech · Opening Remarks
- "The unemployment rate was 4.3 percent in January and currently sits at 4.1 percent — a rate consistent with what I consider to be maximum employment." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- "Coming into the summer, I was asking myself whether policy was restrictive enough to deliver 2 percent inflation — or whether a somewhat higher federal funds rate might be needed." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- "That's why I supported raising the federal funds rate by 25 basis points at last week's meeting." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- "This recalibration brings policy closer to what I believe is needed to return inflation to 2 percent at a pace that appropriately balances inflation risks with risks to the labor market." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- "Looking ahead, if conditions evolve as I expect, some modest further tightening may be warranted." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- "But let me be clear: returning inflation to 2 percent is non-negotiable, and I will support the policy path that gets us there while carefully weighing risks to the labor market along the way." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]

### 2026-05-19 · speech · Navigating Uncertainty: Inflation, Labor Markets, and the Stance of Monetary Policy
- "Policy is mildly restrictive and that restrictiveness is helping to keep inflation pressures in check while the labor market remains stable." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]
- "Some projects are being put on hold until there's more clarity." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]
- "If households and businesses anticipate that supply shocks will leave a lasting impact on inflation, then monetary policy might need to be tightened to align inflation expectations with our 2 percent goal." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]
- "After five years of elevated inflation and a series of supply shocks, this is a real concern." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]
- "I want to be clear: I believe monetary policy is in a good place now." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]
- "However, I think it is healthy that market participants have taken on board scenarios where the funds rate remains unchanged for an extended period, as well as scenarios where further tightening becomes necessary." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]

### 2026-03-27 · speech · Monetary Policy and Productivity
- "If growth is above potential and threatens to create inflation, the funds rate should be above R*." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "If a negative shock to demand threatens high unemployment, the funds rate should be below R* to help offset the shock." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "Long-run R* provides a reference point that helps in assessing whether monetary policy is restrictive, accommodative, or neutral." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "If that’s the case, monetary policy does not need to adjust." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "But if it’s not the case and policy stays on hold, inflationary pressures could build." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "And, of course, in real time, we won’t know if the growth we are seeing is a reflection of productivity gains or overheating." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "Put simply, if inflation were at the 2-percent target, I would feel more comfortable being patient, keeping monetary policy on hold and waiting to see if a hypothetical growth surge puts upward pressure on inflation." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "But if inflation is above 2 percent and has been for some time, I would be more cautious." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]
- "Meeting after meeting, FOMC members anticipated they would need to raise rates, expecting inflationary pressures to emerge." [speech:paulson:2026-03-27:260327-macroeconomics-and-monetary-policy-conference]

### 2026-03-06 · speech · Discussion Points on “Private Canaries: The Value of Private-Sector Data for U.S. Monetary
- "This graph (see slide 9) shows you federal funds futures rate expectations in two different time periods." [speech:paulson:2026-03-06:260306-2026-us-monetary-policy-forum]

### 2026-01-14 · speech · Economic Trends and Opportunities for Philadelphia
- "At Committee meeting after Committee meeting, FOMC members anticipated raising rates at the next meeting, assuming they would see inflationary pressures emerge." [speech:paulson:2026-01-14:260114-economic-trends-and-opportunities-for-philadelphia]
- "That credibility allowed the Committee to be patient, to hold rates steady, and eventually even lower them, without fueling inflation or inflationary expectations." [speech:paulson:2026-01-14:260114-economic-trends-and-opportunities-for-philadelphia]
- "If all of that happens, then some modest further adjustments to the funds rate would likely be appropriate later in the year." [speech:paulson:2026-01-14:260114-economic-trends-and-opportunities-for-philadelphia]
- "At the same time, I will be paying close attention to both cyclical and structural influences on the economy, including AI and deregulation, and what they may mean for the health of the labor market, progress on inflation, and the restrictiveness of monetary policy." [speech:paulson:2026-01-14:260114-economic-trends-and-opportunities-for-philadelphia]

### 2026-01-03 · speech · Thoughts on the U.S. Economy and the Year Ahead
- "At Committee meeting after Committee meeting, FOMC members anticipated raising rates at the next meeting, assuming they would see inflationary pressures emerge." [speech:paulson:2026-01-03:260103-thoughts-on-the-us-economy-and-the-year-ahead]
- "That credibility allowed the Committee to be patient, to hold rates steady, and eventually even lower them, without fueling inflation or inflationary expectations." [speech:paulson:2026-01-03:260103-thoughts-on-the-us-economy-and-the-year-ahead]
- "If all of that happens, then some modest further adjustments to the funds rate would likely be appropriate later in the year." [speech:paulson:2026-01-03:260103-thoughts-on-the-us-economy-and-the-year-ahead]
- "At the same time, I will be paying close attention to both cyclical and structural influences on the economy, including AI, and what they may mean for the health of the labor market, progress on inflation, and the restrictiveness of monetary policy." [speech:paulson:2026-01-03:260103-thoughts-on-the-us-economy-and-the-year-ahead]

### 2025-12-12 · speech · Economic Outlook
- "With inflation too high and the labor market bending, but not breaking, that means balancing the risk that inflation stays too high against the risk that employment deteriorates as we manage the process of getting to our goals." [speech:paulson:2025-12-12:251212-economic-outlook]
- "By lowering rates, when inflation was improving and the labor market was slowing, the FOMC was acknowledging the improved inflation picture and keeping labor market risks contained." [speech:paulson:2025-12-12:251212-economic-outlook]
- "Lower rates have helped to keep the risks to the labor market and inflation in balance." [speech:paulson:2025-12-12:251212-economic-outlook]

## Evidence for Jerome H. Powell

# Evidence digest — Jerome H. Powell

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-05-31 (181 days before the Fed-communication cutoff 2026-11-28) — **STALE: more than a month before the cutoff; treat the current view as inferred**.
Evidence status: **thin** (D22 (applied to Powell 2026-11-12)). Former Chair, now a governor. Only 1 economy item in the October and December windows (even with the 12-month window); his other items are about Fed independence (Jan 11 statement, May 31 award remarks). His March and April 2026 press conferences as Chair fall in the September window only. Same treatment as Kashkari: profile marked thin evidence.

### 2026-03-21 · speech · Acceptance Remarks
- "In a speech at the Economic Club of Chicago on May 19, 1982, with unemployment above 9 percent and critics calling for him to change course, Volcker acknowledged the pain of wringing out inflation through high interest rates but held out the prospect of a return to price stability, and with it a much brighter future." [speech:powell:2026-03-21:powell20260321a-htm]

## Evidence for Christopher J. Waller

# Evidence digest — Christopher J. Waller

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-20 (8 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-11-10: "But inflation remains too high, so I will explain why I believe further tightening of monetary policy will be needed, sooner rather than later, to return inflation to a path that will reach 2 percent in the medium term." [speech:waller:2026-11-10:waller20261110a-htm]
- 2026-10-08: "Suppose that a majority of FOMC voters decide that policy needs to be more restrictive and that it is fairly clear to the public that some tightening is likely." [speech:waller:2026-10-08:waller20261008a-htm]
- 2026-09-03: "If the incoming data for August show this improvement has been fleeting, then it may be appropriate to raise the policy rate when the FOMC meets on September 15 and 16." [speech:waller:2026-09-03:waller20260903a-htm]
- 2026-09-03: "This type of communication is most warranted when the policy rate is at the effective lower bound and additional communication is needed to guide market expectations.4 For example, by September 2021 it was clear to me that we needed to raise the policy rate to deal with accelerating inflation." [speech:waller:2026-09-03:waller20260903a-htm]
- 2026-09-03: "If this continues in the data due over the next two weeks, I would be inclined to support holding the target for the federal funds rate at its current setting." [speech:waller:2026-09-03:waller20260903a-htm]
- 2026-07-13: "When inflation is well above its target and the labor market is near full employment and stable, any serious policy rule calls for raising the policy rate to bring down inflation." [speech:waller:2026-07-13:waller20260713a-htm]

### 2026-11-10 · speech · The Economic Outlook and Some Thoughts on Labor Market Dynamism
- "But inflation remains too high, so I will explain why I believe further tightening of monetary policy will be needed, sooner rather than later, to return inflation to a path that will reach 2 percent in the medium term." [speech:waller:2026-11-10:waller20261110a-htm]
- "As I said in a speech a couple weeks before then, my rationale was that the Committee's communication about the likely tightening of policy had already led financial markets to price in some tightening.2 When this communication is clear and credible, what really matters is that those hikes are eventually carried out—it is not necessary, for example, to raise rates at consecutive meetings." [speech:waller:2026-11-10:waller20261110a-htm]
- "If, however, the hikes are not carried out, markets will reduce expectations of rate hikes and rates will immediately fall, which would loosen monetary policy in an undesirable way." [speech:waller:2026-11-10:waller20261110a-htm]
- "So, while the precise timing of the hikes doesn't matter, ensuring that the promised hikes are implemented in a reasonable period of time does." [speech:waller:2026-11-10:waller20261110a-htm]
- "Workers in new jobs are less inclined to change jobs again, and that may be limiting job-switching." [speech:waller:2026-11-10:waller20261110a-htm]
- "If this is a large factor, it may be temporary—workers are in their jobs for a median of three years before switching again, and we are nearing that threshold for the last of the pandemic job switchers." [speech:waller:2026-11-10:waller20261110a-htm]
- "Both these developments may reflect a labor market that is not as healthy as the headline unemployment rate indicates, with implications for the longer-term path of monetary policy." [speech:waller:2026-11-10:waller20261110a-htm]
- "If hires and separations are low because worker matches have improved, then this may be a boost to productivity and can be largely ignored in assessing the state of the labor market." [speech:waller:2026-11-10:waller20261110a-htm]
- "This means that even if, as I expect, the monthly rate of inflation improves in October, I am leaning toward supporting an increase in our policy rate of 25 basis points at the FOMC's December meeting." [speech:waller:2026-11-10:waller20261110a-htm]
- "But if the October CPI inflation data out later today are similar to the past two monthly readings—with core CPI inflation around 0.3 percent or even higher—then a stronger policy move may be needed." [speech:waller:2026-11-10:waller20261110a-htm]
- "In that case, I believe a 50 basis point hike in the policy rate should be considered at the December meeting." [speech:waller:2026-11-10:waller20261110a-htm]

### 2026-10-08 · speech · The Signaling Value of the Summary of Economic Projections
- "As you know, in September the Federal Open Market Committee (FOMC) voted to raise our policy rate 25 basis points to 3.75 percent to 4 percent after nine months during which we held it steady." [speech:waller:2026-10-08:waller20261008a-htm]
- "When the FOMC cut rates from September through December 2025, we did so with inflation fairly close to our 2 percent target, after accounting for tariff effects that research found were passing through measures of inflation." [speech:waller:2026-10-08:waller20261008a-htm]
- "Suppose that a majority of FOMC voters decide that policy needs to be more restrictive and that it is fairly clear to the public that some tightening is likely." [speech:waller:2026-10-08:waller20261008a-htm]
- "Second, policymakers could use a strong form of forward guidance and communicate their support for raising the policy rate, let's say, every other meeting by 25 basis points until a total of 75 basis points worth of hikes has been enacted." [speech:waller:2026-10-08:waller20261008a-htm]
- "The projections submitted at the September meeting showed that a large majority of FOMC participants believe it will be appropriate to raise rates at least once more this year." [speech:waller:2026-10-08:waller20261008a-htm]
- "Between the SEP and policymakers' outlook speeches that encompass their interpretation of additional economic data, markets have interpreted that the Committee is likely to raise the policy rate 50 basis points in the coming months." [speech:waller:2026-10-08:waller20261008a-htm]

### 2026-09-03 · speech · The Economic Outlook and Some Comments on My Policy Communication
- "If this continues in the data due over the next two weeks, I would be inclined to support holding the target for the federal funds rate at its current setting." [speech:waller:2026-09-03:waller20260903a-htm]
- "But there continues to be considerable uncertainty about how military conflicts, trade policy, and artificial intelligence (AI) will affect prices and economic activity." [speech:waller:2026-09-03:waller20260903a-htm]
- "If the incoming data for August show this improvement has been fleeting, then it may be appropriate to raise the policy rate when the FOMC meets on September 15 and 16." [speech:waller:2026-09-03:waller20260903a-htm]
- "After a description of my outlook for the economy and monetary policy, I will offer some thoughts on how I communicate those views to the public." [speech:waller:2026-09-03:waller20260903a-htm]
- "If there is continued progress toward our 2 percent goal, then I am willing to support holding the policy rate at its current level." [speech:waller:2026-09-03:waller20260903a-htm]
- "But if inflation comes in hot, I would consider a rate hike." [speech:waller:2026-09-03:waller20260903a-htm]
- "So I was willing to be patient and see if the disinflation would continue." [speech:waller:2026-09-03:waller20260903a-htm]
- "This type of communication is most warranted when the policy rate is at the effective lower bound and additional communication is needed to guide market expectations.4 For example, by September 2021 it was clear to me that we needed to raise the policy rate to deal with accelerating inflation." [speech:waller:2026-09-03:waller20260903a-htm]

### 2026-07-13 · speech · Monetary Policy at a Crossroads
- "While the main effect of higher rates then was to reduce vacancies—rather than employment—there is a much greater risk now that tighter monetary policy could drive up unemployment and even risk a recession.8 Another sign that the labor market isn't as tight is provided by data on nominal wage growth." [speech:waller:2026-07-13:waller20260713a-htm]
- "When inflation is well above its target and the labor market is near full employment and stable, any serious policy rule calls for raising the policy rate to bring down inflation." [speech:waller:2026-07-13:waller20260713a-htm]
- "But if inflation is above target and inflation expectations are unanchored, the central bank faces two problems—getting inflation back down and re-anchoring inflation expectations." [speech:waller:2026-07-13:waller20260713a-htm]
- "This will typically require significantly larger and faster rate hikes for the same degree of above-target inflation." [speech:waller:2026-07-13:waller20260713a-htm]
- "Furthermore, the hikes would need to be more persistent to keep inflation down and to re-anchor inflation expectations." [speech:waller:2026-07-13:waller20260713a-htm]

### 2026-07-06 · speech · Two Thoughts on the Transmission of Monetary Policy
- "At "Challenges for Monetary Policy Transmission in a Changing World," a conference sponsored by the Bank of Italy for the research network initiated by the European System of Central Banks, Rome, Italy Thank you, Isabel, and thank you to the organizers for the invitation to be part of this discussion.1 As we get closer to the dinner hour, I will give you two thoughts to chew on about how monetary policy transmission has worked in the recent past and how that affects my view of appropriate actions when facing current challenges." [speech:waller:2026-07-06:waller20260706a-htm]
- "Based on past experience, a considerable share of the economic profession believed that the rapid tightening of financial conditions needed to bring down inflation would unavoidably cause a sharp increase in unemployment." [speech:waller:2026-07-06:waller20260706a-htm]
- "That rise effectively shaved off about 6 months from the usual 12- to 24-month lag that one might conjecture would be needed to see the 200 basis points of actual tightening affect the economy." [speech:waller:2026-07-06:waller20260706a-htm]
- "But forward guidance can impair policy transmission if the guidance is too strong or rigid.4 A case in point is the forward guidance the FOMC adopted in September 2020 when it said that liftoff from the effective lower bound would occur when conditions were consistent with maximum employment and when inflation had risen to 2 percent and was "on track to moderately exceed 2 percent for some time."5 In addition, the FOMC's guidance signaled that rate increases were on hold until tapering was well under way." [speech:waller:2026-07-06:waller20260706a-htm]

## Evidence for Lisa D. Cook

# Evidence digest — Lisa D. Cook

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-20 (8 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-11-20: "I preferred to raise the target range another 1/4 percentage point." [speech:cook:2026-11-20:cook20261120a-htm]
- 2026-11-20: "When trade relationships between major economies are altered, other countries must decide how to respond: whether to deepen commercial ties elsewhere, reconfigure supply chains, or wait for greater clarity before committing to new investment." [speech:cook:2026-11-20:cook20261120a-htm]
- 2026-09-28: "We could lower the federal funds rate in an attempt to bring down high unemployment, but that could risk fueling inflation." [speech:cook:2026-09-28:cook20260928a-htm]
- 2026-09-28: "The labor market appears to be well positioned to handle an increase in rates." [speech:cook:2026-09-28:cook20260928a-htm]
- 2026-08-05: "Still, I would support an increase, if it becomes necessary to bring inflation down." [speech:cook:2026-08-05:cook20260805a-htm]
- 2026-05-27: "But as a student of Paul Romer and endogenous growth more generally, I have been waiting for this moment when the post-WWII investment in the knowledge economy would increase the arrival rate of ideas." [speech:cook:2026-05-27:cook20260527a-htm]

### 2026-11-20 · speech · The U.S. Economy in Global Context
- "When trade relationships between major economies are altered, other countries must decide how to respond: whether to deepen commercial ties elsewhere, reconfigure supply chains, or wait for greater clarity before committing to new investment." [speech:cook:2026-11-20:cook20261120a-htm]
- "The Federal Open Market Committee in September raised the target range for the federal funds rate to 3-3/4 to 4 percent to support a timelier return to the 2 percent objective." [speech:cook:2026-11-20:cook20261120a-htm]
- "I preferred to raise the target range another 1/4 percentage point." [speech:cook:2026-11-20:cook20261120a-htm]
- "Two main reasons informed my decision to dissent." [speech:cook:2026-11-20:cook20261120a-htm]
- "As a result, holding our policy rate steady will lead to a positive and widening output gap and increasing inflationary pressure." [speech:cook:2026-11-20:cook20261120a-htm]
- "Inflation has been above target for more than five and a half years, and every additional day poses greater risk that price- and wage-setters will adjust their inflation expectations upward." [speech:cook:2026-11-20:cook20261120a-htm]
- "In a different environment, the Committee could afford to be patient, but I continue to believe that in this economic climate we do not have that luxury." [speech:cook:2026-11-20:cook20261120a-htm]
- "Based on the most recent data available at the time, I saw risks to our mandate tilting toward inflation and noted that the longer inflation remains above target, the greater the probability that higher inflation will become entrenched in expectations." [speech:cook:2026-11-20:cook20261120a-htm]

### 2026-09-30 · speech · The Dual Mandate in Rural America
- "As you can see in Figure 1, the unemployment rate in rural communities has generally been quite close to the national unemployment rate, with the exception of the pandemic period when it rose less and recovered more quickly." [speech:cook:2026-09-30:cook20260930a-htm]

### 2026-09-28 · speech · An Update on AI and the Economy
- "I will continue to monitor closely the speed, direction, and magnitude of AI development as I assess the economic outlook, the appropriate path of monetary policy, and financial stability." [speech:cook:2026-09-28:cook20260928a-htm]
- "It is limited, because higher productivity not only raises the economy's potential supply but also raises demand through the expectation of higher future wages, better returns on investment, and the accompanying gains in wealth." [speech:cook:2026-09-28:cook20260928a-htm]
- "This could happen. if the productivity gains were highly concentrated among higher-income consumers who tend to spend less of each additional dollar of income or wealth; if productivity gains are not passed on to wages because of low worker bargaining power; or if a painful stretch of job reallocation leaves unemployment higher and confidence lower, increasing households' precautionary savings." [speech:cook:2026-09-28:cook20260928a-htm]
- "AI and the Labor Market While AI's implications for inflation are increasingly notable, the technology's potential effects on the labor market have long captured the public's attention and deserve policymakers' close study." [speech:cook:2026-09-28:cook20260928a-htm]
- "In that case, we at the Fed would have limited tools." [speech:cook:2026-09-28:cook20260928a-htm]
- "We could lower the federal funds rate in an attempt to bring down high unemployment, but that could risk fueling inflation." [speech:cook:2026-09-28:cook20260928a-htm]
- "The labor market appears to be well positioned to handle an increase in rates." [speech:cook:2026-09-28:cook20260928a-htm]

### 2026-08-05 · speech · Outlook for the U.S. and Alaskan Economies
- "Taken together, these developments have shifted the balance of risks toward inflation and away from the labor market." [speech:cook:2026-08-05:cook20260805a-htm]
- "As I have described, inflation is too high, and I consider the risks to the inflation side of the dual mandate higher than the risks to the employment side at this point." [speech:cook:2026-08-05:cook20260805a-htm]
- "Still, I would support an increase, if it becomes necessary to bring inflation down." [speech:cook:2026-08-05:cook20260805a-htm]
- "If I do not see signs of continued disinflation soon, I am prepared to act." [speech:cook:2026-08-05:cook20260805a-htm]
- "With five years of above-target inflation, the risk grows that higher inflation may become entrenched in price- and wage-setting behavior, leading to persistence that would be much harder for us to attack." [speech:cook:2026-08-05:cook20260805a-htm]
- "Thus, while we might be able to afford to wait for longer in a different environment, we do not have that luxury in this one." [speech:cook:2026-08-05:cook20260805a-htm]

### 2026-07-15 · speech · Economic Outlook
- "Though the labor market had been fairly solid through that spring, many forecasters expected the unemployment rate would step up, as uncertainty related to trade policy weighed on the economy." [speech:cook:2026-07-15:cook20260715a-htm]
- "As a whole, I see a notable shift in the balance of risks relative to a year or so ago, with inflation risks now outweighing employment risks." [speech:cook:2026-07-15:cook20260715a-htm]
- "Firms' pricing and wage decisions may depend more on what inflation has been rather than its source—implying a risk that the high inflation we have seen boosts inflation going forward.6 Nevertheless, I am comforted that medium- and long-run inflation expectations appear mostly anchored." [speech:cook:2026-07-15:cook20260715a-htm]
- "I look forward to engaging with my fellow Committee members at our next meeting in two weeks." [speech:cook:2026-07-15:cook20260715a-htm]

### 2026-05-27 · speech · The Opportunities and Risks AI Presents for the Economy and Financial System
- "But as a student of Paul Romer and endogenous growth more generally, I have been waiting for this moment when the post-WWII investment in the knowledge economy would increase the arrival rate of ideas." [speech:cook:2026-05-27:cook20260527a-htm]
- "I see elevated risks to both sides of our mandate, and from a risk-management perspective, I currently believe that the right course of action is to hold rates steady." [speech:cook:2026-05-27:cook20260527a-htm]
- "However, I want to be clear about my risk assessment: The risks remain tilted toward higher inflation.4 In my baseline forecast, disinflation should resume in upcoming months without having to raise rates." [speech:cook:2026-05-27:cook20260527a-htm]

### 2026-02-24 · speech · Opening Remarks for the “AI and Productivity across the Economy” Panel
- "First, if AI continues to raise productivity, economic growth could remain strong, even as churn in the labor market leads to an increase in unemployment." [speech:cook:2026-02-24:cook20260224a-htm]
- "To recall, the neutral rate is a long-run concept that articulates the equilibrium level of interest rates that is noninflationary and consistent with maximum employment." [speech:cook:2026-02-24:cook20260224a-htm]
- "This could reverse when the AI productivity gains are more fully realized or if the labor market transition leads to a rise in income inequality, such that well-off consumers receive a larger share of income, which could lower the neutral rate, all else equal." [speech:cook:2026-02-24:cook20260224a-htm]

### 2026-02-04 · speech · Economic Outlook
- "I would note that measures of short-run inflation expectations have fallen since last spring and longer-run inflation expectations measures have been stable." [speech:cook:2026-02-04:cook20260204a-htm]
- "While the unemployment rate has shown signs of stabilization, the lack of dynamism in the labor market likely makes it susceptible to downside shocks." [speech:cook:2026-02-04:cook20260204a-htm]
- "Overall, uncertainty about the outlook remains elevated, although I believe the labor market will continue to be supported by the three rate cuts last year." [speech:cook:2026-02-04:cook20260204a-htm]

## Evidence for Beth M. Hammack

# Evidence digest — Beth M. Hammack

Snapshot `2026-12-09-final`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-11-17 (11 days before the Fed-communication cutoff 2026-11-28).

### Key stance statements (strongest, newest first)
- 2026-10-12: "Based on current conditions, forecasts, and risks to the inflation side of our mandate, I believe a restrictive policy stance will be needed for us to reach our destination in a timely fashion." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- 2026-07-31: "At this week’s meeting of the Federal Open Market Committee (FOMC), I dissented in favor of raising the federal funds rate." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- 2026-06-02: "While higher inflation usually calls for more restrictive monetary policy, a softer labor market usually calls for more accommodative monetary policy." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- 2026-06-02: "If inflation persists at an elevated rate, then more restrictive monetary policy could well be needed to bring inflation back to 2 percent in a timely fashion." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- 2026-06-02: "In this case, policy could remain on hold for some time to balance weaker prospects for the labor market with elevated inflation." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- 2026-02-10: "At this point, I believe monetary policy is in a good place to stay on hold as we assess the incoming data and weigh if, and how, policy may need to adjust further." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]

### 2026-11-17 · speech · Lessons from a Burning River
- "When we set our policy rate, we influence overnight money market rates and the expected future path of short-term rates." [speech:hammack:2026-11-17:sp-20261117-lessons-from-a-burning-river]
- "The first role, plumbing, is implementing day-to-day monetary policy to maintain the fed funds rate within the target range set by the FOMC." [speech:hammack:2026-11-17:sp-20261117-lessons-from-a-burning-river]
- "However, asset purchases can provide additional monetary stimulus when the policy rate is constrained by the effective lower bound." [speech:hammack:2026-11-17:sp-20261117-lessons-from-a-burning-river]

### 2026-11-05 · speech · Reserve Currencies and Stablecoins
- "Headline PCE inflation was 3.6 percent in September, and core PCE inflation was 3.1 percent." [speech:hammack:2026-11-05:sp-20261105-reserve-currencies-and-stablecoins]
- "I expect that monetary policy will need to move to a restrictive stance to bring inflation back to 2 percent in a timely manner." [speech:hammack:2026-11-05:sp-20261105-reserve-currencies-and-stablecoins]
- "This strategy would also reduce the risk of having policy fall behind where it needs to be and an inflationary mindset take hold." [speech:hammack:2026-11-05:sp-20261105-reserve-currencies-and-stablecoins]

### 2026-10-12 · speech · Trimming the Sails: Communicating My Reaction Function
- "Based on current conditions, forecasts, and risks to the inflation side of our mandate, I believe a restrictive policy stance will be needed for us to reach our destination in a timely fashion." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- "For example, when inflation is too high, monetary policymakers tend to raise interest rates to bring inflation back down." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- "The original Taylor rule provides one reaction function that relates the federal funds rate to the equilibrium real rate, inflation, and the state of the real economy." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- "Forward guidance is a specific tool: an explicit commitment about the future path of policy, typically deployed when the federal funds rate is at the effective lower bound, like it was following the financial crisis." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- "The Center also produces alternative inflation measures—median CPI, trimmed-mean CPI, and median PCE inflation among them—in an attempt to remove some of the volatility from inflation measures and extract the medium-term inflation trend." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- "They are likely to be more persistent and usually require a more restrictive policy to reign them in." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]

### 2026-07-31 · dissent statement · Statement from Federal Reserve Bank of Cleveland president Beth Hammack regarding her vote
- "At this week’s meeting of the Federal Open Market Committee (FOMC), I dissented in favor of raising the federal funds rate." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "Inflation has been too high for too long." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "In my view, now is the time for the FOMC to act to speed the return of PCE inflation to our 2 percent objective and deliver on our commitment to price stability for the American people." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "The longer that high inflation persists, the more challenging and costly it can be to bring it back down." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "Inflation has remained stubbornly above 2 percent for more than five years, and I am not confident it will return to our objective on its own." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "Supply-side factors, including energy prices, have boosted inflation this year, but I see inflationary pressures coming from the demand side of the economy, as well." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "What I have heard from across the Fourth Federal Reserve District reinforces this view: Businesses describe pricing pressures as broadening rather than fading, and consumers are expressing despair over persistently higher prices." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "Given the stability of the labor market, with the unemployment rate near my estimate of maximum employment, I view high inflation as the more pressing problem." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "A higher federal funds rate would help restrain economic activity and reduce inflationary pressures." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "I preferred to move at our recent meeting because I did not see the current policy stance as appropriately restrictive." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "A wide range of viewpoints is critical to any deliberative process, and I appreciate the robustness of our monetary policy discussions." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- "I look forward to continuing to work with my fellow FOMC colleagues to deliver on our mandate of maximum employment and price stability." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]

### 2026-06-02 · speech · It Takes Two to Make an Economy Go Right
- "While higher inflation usually calls for more restrictive monetary policy, a softer labor market usually calls for more accommodative monetary policy." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "In this case, policy could remain on hold for some time to balance weaker prospects for the labor market with elevated inflation." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "Alternatively, a sharper downturn in spending and the labor market could warrant a more accommodative stance of policy, although I see this as less likely." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "If inflation persists at an elevated rate, then more restrictive monetary policy could well be needed to bring inflation back to 2 percent in a timely fashion." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "There is an additional risk from inflation that bears watching." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "If we wait for definitive evidence that high inflation has become embedded in the economy, it may require larger policy adjustments, at greater cost." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "Let me close by coming back to the song “It Takes Two,” our 1988 ear worm." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]

### 2026-05-01 · dissent statement · Statement from Federal Reserve Bank of Cleveland President Beth Hammack regarding her vote
- "Uncertainty around the economic outlook has increased in 2026 and makes the future path for monetary policy more uncertain, as well." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "At this week’s FOMC meeting, I supported holding the federal funds rate steady." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "I dissented from the post-meeting statement because I did not believe it was appropriate to include an easing bias around the future path for monetary policy." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "The current FOMC statement references language around “additional adjustments.”" [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "This forward guidance was put into the statement to signal a pause rather than an end to the easing cycle." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "I see this clear easing bias as no longer appropriate given the outlook." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "Activity in the US economy has been resilient thus far in 2026, and the unemployment rate has been little changed near my estimate of full employment since last summer." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "Inflation pressures continue to be broad based, and rising oil prices present an additional source of inflationary pressure." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "Uncertainty around the economic outlook is elevated, with upside risks to inflation and downside risks to growth and employment." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "A wide range of viewpoints is a cornerstone of our robust policy process." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "I look forward to continuing to work with FOMC colleagues to set monetary policy toward our goals of maximum employment and price stability." [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
- "“Statement from Federal Reserve Bank of Cleveland President Beth Hammack regarding her vote at the Federal Open Market Committee’s April 28–29, 2026 meeting.”" [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]

### 2026-03-06 · speech · Remarks for the Panel: On the Safe-Haven Status of the Dollar
- "Given this combination and recent rate reductions, I believe policy is in a good position." [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar]
- "Under my base case, I think policy should be on hold for quite some time as we see evidence that inflation is coming down and the labor market stabilizes further." [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar]
- "The Congressional Budget Office warns that continued growth in US debt likely will slow economic growth, raise interest payments to foreigners, and pose risks to the economic and fiscal outlook." [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar]
- "If this scenario should unfold, foreigners, who hold about a third of all privately held US public debt, may choose to diversify out of dollar assets, or they could demand higher interest rates to compensate for additional perceived risk." [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar]

### 2026-02-10 · speech · Recipe for a Thriving US Economy: Strong Banks, Patient Policy, and an Independent yet Acc
- "It’s appropriate to ease rules that have unnecessarily curtailed de novo entry." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "At this point, I believe monetary policy is in a good place to stay on hold as we assess the incoming data and weigh if, and how, policy may need to adjust further." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "If we see progress on both sides of our mandate, that tells me that our policy rate is already at the right setting and that we should hold it there." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "Rather than trying to fine tune the funds rate, I’d prefer to err on the side of patience as we assess the impact of recent rate reductions and monitor how the economy performs." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
