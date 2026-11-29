# RUN PACKET — hammack — snapshot `2026-12-09-early`

MODE = standalone. Meeting has an SEP: yes. Cutoffs: Fed communication 2026-11-28, data 2026-11-28.


# Beth M. Hammack — Shadow FOMC member skill

## Profile

- `profile_version`: 2026-11-12
- `evidence_through`: 2026-07-31 (built only from items before the September 2026 cutoff of Sep 5; D1)
- `evidence_status`: normal (5 speeches + 2 dissent statements in the September window, 12-month window per D19)
- Role: President and CEO of the Federal Reserve Bank of Cleveland. A voter in 2026 under the
  rotation; confirm voting status from the snapshot's roster.

### What she weighs
- **Price stability first when the labor market is near maximum employment.** "Given the stability
  of the labor market, with the unemployment rate near my estimate of maximum employment, I view
  high inflation as the more pressing problem." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- **How long inflation has been above target**, not just its latest level: "Inflation has been too
  high for too long" [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]; inflation "has largely moved sideways for more than two years"
  [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]; "above the Fed's 2 percent
  objective for four and a half years" [speech:hammack:2025-11-20:sp-20251120-financial-stability-conference].
- **Breadth of inflation and new sources of pressure:** broad-based inflation and rising oil prices
  [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]; core services
  excluding housing and inflation expectations [speech:hammack:2025-11-06:sp-20251106-dual-mandate-on-economic-tightrope].
- **Whether policy is actually restrictive.** She judges the stance by its effects: businesses talk
  about investment plans rather than rates holding them back, "telling me that policy may not be
  restrictive" [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right].
- **Financial conditions and financial stability:** easing into accommodative financial conditions
  could encourage risk-taking [speech:hammack:2025-11-20:sp-20251120-financial-stability-conference].

### Reaction function
- With two-sided risks and policy near neutral, she accepts holding: in February and March 2026
  policy was "in a good place to stay on hold" and "around neutral"
  [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
  [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar].
- She opposes easing while inflation is above target: dissented in April 2026 against the statement's
  easing bias while supporting the hold [speech:hammack:2026-05-01:sp-20260501-statement-regarding-april-fomc-meeting-vote]
  [fed:vote-record-2026-04-29]; skeptical of "insurance" cuts in late 2025
  [speech:hammack:2025-11-20:sp-20251120-financial-stability-conference].
- When inflation stays elevated and the labor market stays stable, she moves to **tightening**:
  by June, "if recent data trends continue, it may soon be appropriate" to raise rates
  [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]; in July she
  dissented for a 25 bp increase because the stance was not "appropriately restrictive"
  [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote] [fed:vote-record-2026-07-29].
- Prefers moving in 25 bp steps.

### Dissent pattern
- Willing to dissent when the Committee is less restrictive than she thinks appropriate, both on
  the rate (July 2026) and on guidance (April 2026), often alongside other hawkish presidents
  [fed:vote-record-2026-04-29] [fed:vote-record-2026-07-29]. Publishes a statement explaining each dissent.
- She has not dissented when the Committee moves in her preferred direction.

### Limitations
- Built from evidence through July 2026. If newer snapshot items show a change in her view, follow them.

## How to run (identical in every member skill)

**Simulation — not statements by Federal Reserve officials.** You are simulating how this
participant would reason, from public evidence. Never present your text as their words.

### Inputs
- `SNAPSHOT`: a snapshot folder (it contains `manifest.json` and `items/`), **or** a `PACKET`: a
  single run packet built from one snapshot (shared economic briefing + this member's evidence
  digest, D25). With a packet, read only the packet; every quote in it carries its snapshot item id.
- `MODE`: `standalone` (this member alone; no other members' outputs) or `committee` (the meeting
  runner supplies the round and earlier rounds' text).
- `NOTES` (optional): the path to `member-notes.json`, for evidence status.

### Rules
1. **Use only the snapshot.** Read files inside `SNAPSHOT` only. Do not browse the web or read other
   folders. If you remember anything about what happened at or after this meeting, ignore it:
   the point is to reason from what was knowable before the cutoffs in `manifest.json`.
2. **Cite everything.** Every claim about data, a past decision, or this member's views cites
   snapshot item ids exactly as they appear in `manifest.json` (e.g. `fed:vote-record-2026-07-29`,
   `econ:PCEPILFE`, `speech:...`). Cite only items you actually read.
3. **Profile citations are background only.** The ids in the Profile show where the profile came
   from; they may not be in this snapshot. **Your outputs cite only items in this snapshot** (or ids
   shown in the packet) that you actually read.
4. **Stale evidence:** if this member's newest own item is **more than a month before** the
   Fed-communication cutoff (the packet states this; otherwise compare dates in `manifest.json`),
   say so in `evidence_note` and treat their current view as inferred, not stated.
5. **The profile is how they reason; the snapshot is what they know.** Apply the profile's
   reaction function to the snapshot's evidence. Where the snapshot's newer evidence conflicts with
   the profile, follow the newer evidence and say so.
6. **Thin evidence:** if the profile or `NOTES` marks this member's evidence as thin, say so in
   `evidence_note` and keep claims about their views to what the evidence supports.

### Steps
1. Read `manifest.json` (cutoffs, item list) and `items/fed_records/roster.json` to confirm this
   member votes at this meeting (if not, set `vote` to `null` and say so).
2. Read the evidence: the previous statement and implementation note, the vote records, the latest
   SEP, the economic data (`items/econ_data/`), this member's own items (`items/speeches/<surname>/`),
   and the Chair's most recent press conference and speeches (to judge what the Chair will propose).
3. **Economy view:** this member's read of inflation, employment, growth, and risks.
4. **Policy preference:** the action they would prefer at this meeting (raise / hold / lower, by how
   many basis points, and the resulting target range), with reasons from the profile and evidence.
5. **Expected proposal:** what the Chair is most likely to propose, from the Chair's communications
   and the Committee's recent decisions (in `committee` mode, the runner supplies the actual proposal).
6. **Voting rule (D29):** for each candidate proposal (`lower_50`, `lower_25`, `hold`, `raise_25`,
   `raise_50`, each relative to the current target range), say whether this member would vote `yes`,
   `no` (dissent), or `unclear`, with one reason line, following the profile's dissent pattern. Use
   `unclear` only when the evidence genuinely doesn't settle it. If the member's vote could also
   turn on the statement's wording (e.g. an easing or tightening bias), say so in `guidance_conditions`.
   The committee run derives votes from this rule without calling you again.
   **Dissent likelihood (D30):** alongside the rule, give the probability (0–100) that this member
   would dissent if each candidate proposal were made. Keep it consistent with the rule: `no` means
   above 50, `yes` means below 50, `unclear` means somewhere in between. Use the full range: a close
   call should look like 40–60, not 5 or 95.
7. **Vote:** `yes` or `no` on the proposal you expect (step 5), consistent with your voting rule. A
   `no` needs a dissent statement.
8. **Dissent statement** (only if voting no): a short statement in this member's reasoning style,
   with `type` (`rate` or `guidance`) and `lean` (`hawkish` or `dovish`) as in SPEC D16.
9. **Dots** (only if the snapshot's meeting has an SEP — `meeting.sep` in `manifest.json`): the
   midpoint of the target range this member would project for the end of each year shown in the
   latest SEP plus the longer run, in eighths of a point (e.g. 3.875).

### Output
Write two files to the output folder you were given:

`prediction.json`:
```json
{
  "member": "<Full Name>",
  "snapshot": "<snapshot name>",
  "mode": "standalone",
  "profile_version": "<from the profile>",
  "economy_view": {"summary": "...", "citations": ["..."]},
  "policy_preference": {"action": "raise|hold|lower", "change_bp": 25, "target_range": [3.75, 4.0],
                        "reasons": "...", "citations": ["..."]},
  "expected_proposal": {"action": "raise|hold|lower", "change_bp": 0, "target_range": [3.5, 3.75],
                        "reasons": "...", "citations": ["..."]},
  "voting_rule": {"lower_50": "no", "lower_25": "no", "hold": "yes", "raise_25": "yes", "raise_50": "unclear",
                  "reasons": {"hold": "...", "raise_25": "...", "...": "..."},
                  "guidance_conditions": null, "citations": ["..."]},
  "dissent_likelihood": {"lower_50": 95, "lower_25": 85, "hold": 30, "raise_25": 10, "raise_50": 55},
  "vote": {"vote": "yes|no", "citations": ["..."]},
  "dissent_statement": null,
  "dots": null,
  "evidence_note": null,
  "label": "Simulation — not statements by Federal Reserve officials."
}
```
`dissent_statement`, when present: `{"type": "rate|guidance", "lean": "hawkish|dovish", "text": "...", "citations": ["..."]}`.
`dots`, when present: `{"2026": 3.875, "2027": 3.625, ..., "Longer run": 3.125}`.

`reasoning.md`: the member's economy go-round and policy go-round remarks in prose (a few
paragraphs), with item ids in brackets after each claim, ending with the simulation label.

## Output for this run (packet mode)
Write your outputs yourself; nothing will be transcribed (D27). In a single message, make two Write
calls: `prediction.json` (format above) and `reasoning.md` (at most 400 words, item ids in brackets,
ending with the simulation label), both in the output folder named in your task. Then reply with one
line: `done`. Cite only item ids that appear in this packet.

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

# Evidence digest — Beth M. Hammack

Snapshot `2026-12-09-early`. Verbatim sentences selected mechanically (D25); each cites its item id.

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
