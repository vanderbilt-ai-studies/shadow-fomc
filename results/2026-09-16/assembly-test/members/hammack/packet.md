# RUN PACKET — hammack — snapshot `2026-09-16`

MODE = standalone. Meeting has an SEP: yes. Cutoffs: Fed communication 2026-09-05, data 2026-09-15.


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

# Economic briefing — snapshot `2026-09-16`

Meeting 2026-09-15 to 2026-09-16; SEP meeting: yes. Fed-communication cutoff 2026-09-05; data cutoff 2026-09-15. Built mechanically (D25); quotes are verbatim with item ids.

## Roster [fed:roster]
Voters: Kevin Warsh, John C. Williams, Michael S. Barr, Michelle W. Bowman, Lisa D. Cook, Philip N. Jefferson, Anna Paulson, Jerome H. Powell, Christopher J. Waller, Beth M. Hammack, Neel Kashkari, Lorie K. Logan. Chair: Kevin Warsh; Vice Chair: John C. Williams.
Note: Roster is the previous meeting's voters; check for Board changes or alternates since then.

## Previous statement [fed:statement-2026-07-29]

The Federal Open Market Committee approved the following statement for release by a 9 – 3 vote:

The Committee decided to maintain the target range for the federal funds rate at 3-1/2 to 3-3/4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system.

Economic activity is expanding at a solid pace despite elevated uncertainty that owes, in part, to the conflict in the Middle East. Productivity growth and capital investment are strong. Job gains have kept pace with the workforce, and the unemployment rate has changed little.

Inflation remains elevated relative to the Committee's 2 percent goal, in part reflecting supply shocks that have driven price increases in certain sectors, including energy. The Committee will deliver price stability.

Voting against the monetary policy action were Beth M. Hammack, Neel Kashkari, and Lorie K. Logan, who preferred to raise the target range for the federal funds rate by 1/4 percentage point at this meeting.

## Decisions and votes, last 12 months

| Meeting | Target range | Change | Vote | Dissents (type, lean, preferred) | Source |
| --- | --- | --- | --- | --- | --- |
| 2025-09-17 | 4.0–4.25 | -25 bp | 11–1 | Stephen I. Miran (rate, dovish, -50 bp) | [fed:vote-record-2025-09-17] |
| 2025-10-29 | 3.75–4.0 | -25 bp | 10–2 | Stephen I. Miran (rate, dovish, -50 bp); Jeffrey R. Schmid (rate, hawkish, +0 bp) | [fed:vote-record-2025-10-29] |
| 2025-12-10 | 3.5–3.75 | -25 bp | 9–3 | Stephen I. Miran (rate, dovish, -50 bp); Austan D. Goolsbee (rate, hawkish, +0 bp); Jeffrey R. Schmid (rate, hawkish, +0 bp) | [fed:vote-record-2025-12-10] |
| 2026-01-28 | 3.5–3.75 | +0 bp | 10–2 | Stephen I. Miran (rate, dovish, -25 bp); Christopher J. Waller (rate, dovish, -25 bp) | [fed:vote-record-2026-01-28] |
| 2026-03-18 | 3.5–3.75 | +0 bp | 11–1 | Stephen I. Miran (rate, dovish, -25 bp) | [fed:vote-record-2026-03-18] |
| 2026-04-29 | 3.5–3.75 | +0 bp | 8–4 | Stephen I. Miran (rate, dovish, -25 bp); Beth M. Hammack (guidance, hawkish, +0 bp); Neel Kashkari (guidance, hawkish, +0 bp); Lorie K. Logan (guidance, hawkish, +0 bp) | [fed:vote-record-2026-04-29] |
| 2026-06-17 | 3.5–3.75 | +0 bp | 12–0 | none | [fed:vote-record-2026-06-17] |
| 2026-07-29 | 3.5–3.75 | +0 bp | 9–3 | Beth M. Hammack (rate, hawkish, +25 bp); Neel Kashkari (rate, hawkish, +25 bp); Lorie K. Logan (rate, hawkish, +25 bp) | [fed:vote-record-2026-07-29] |

## Market expectations for this meeting (always included)

- "Market outreach and written responses to the Open Market Desk Survey of Market Expectations (Desk survey) indicated that this decline after the June FOMC meeting was attributable in part to investors' perceptions of the Committee's strong resolve to deliver price stability, as reflected in the June FOMC statement and press conference." [fed:minutes-2026-07-29]
- "Market pricing and outreach indicated that, while investors expected no action at the July FOMC meeting as a base case, the market priced in about a one-in-three chance of an increase in the target range for the federal funds rate." [fed:minutes-2026-07-29]
- "At longer horizons, the market was fully pricing in a 25 basis point hike by the September meeting and another one by the end of the first quarter of next year." [fed:minutes-2026-07-29]
- "The median respondent to the Desk survey, by contrast, expected no change in the policy rate this year or the next but expected a rate cut in early 2028." [fed:minutes-2026-07-29]
- "The market-implied policy rate path shifted moderately higher, as did option-implied probability distributions of short-term interest rates." [fed:minutes-2026-07-29]

## Latest SEP (2026-06-17) [fed:sep-2026-06-17]

| Variable | 2026 | 2027 | 2028 | Longer run |
| --- | --- | --- | --- | --- |
| Change in real GDP median | 2.2 | 2.3 | 2.2 | 2.0 |
| Unemployment rate median | 4.3 | 4.3 | 4.2 | 4.2 |
| PCE inflation median | 3.6 | 2.3 | 2.0 | 2.0 |
| Core PCE inflation median | 3.3 | 2.5 | 2.1 |  |
| Federal funds rate median | 3.8 | 3.6 | 3.4 | 3.1 |

Federal funds rate dots (midpoint: count): 2026: 4.375×1, 4.125×5, 3.875×3, 3.625×8, 3.375×1; 2027: 4.375×1, 4.125×2, 3.875×5, 3.625×2, 3.375×3, 3.125×4, 2.875×1; 2028: 3.875×3, 3.625×5, 3.375×2, 3.125×6, 2.875×1; Longer run: 3.875×1, 3.750×1, 3.625×1, 3.500×1, 3.375×2, 3.250×1, 3.125×2, 3.000×7, 2.875×2
Participants: Eighteen participants submitted information in conjunction with the June 16–17, 2026, meeting; one of these 18 participants did not submit projections for 2028.

## Economic data (as first known on the as-of date)

- **Average hourly earnings** [econ:CES0500000003], as of 2026-09-14 (vintage 2026-09-04): 2026-03 37.35, 2026-04 37.41, 2026-05 37.49, 2026-06 37.59, 2026-07 37.65, 2026-08 37.75. Percent change from 12 months earlier: 2026-03 3.43, 2026-04 3.57, 2026-05 3.34, 2026-06 3.38, 2026-07 3.24, 2026-08 3.09
- **CPI inflation** [econ:CPIAUCSL], as of 2026-09-14 (vintage 2026-09-11): 2026-03 330.293, 2026-04 332.407, 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131. Percent change from 12 months earlier: 2026-03 3.29, 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35
- **Core CPI inflation** [econ:CPILFESL], as of 2026-09-14 (vintage 2026-09-11): 2026-03 334.165, 2026-04 335.423, 2026-05 336.121, 2026-06 336.065, 2026-07 336.789, 2026-08 337.765. Percent change from 12 months earlier: 2026-03 2.6, 2026-04 2.74, 2026-05 2.82, 2026-06 2.57, 2026-07 2.47, 2026-08 2.45
- **10-year Treasury yield** [econ:DGS10], as of 2026-09-14 (vintage 2026-09-14): 2026-09 4.77, 2026-09 4.78, 2026-09 4.8, 2026-09 4.83, 2026-09 4.95, 2026-09 4.96
- **Real GDP** [econ:GDPC1], as of 2026-09-14 (vintage 2026-08-26): 2025-01 23548.21, 2025-04 23770.976, 2025-07 24026.834, 2025-10 24055.749, 2026-01 24180.419, 2026-04 24269.613. Quarter-over-quarter growth at an annual rate (percent): 2025-01 -0.65, 2025-04 3.84, 2025-07 4.38, 2025-10 0.48, 2026-01 2.09, 2026-04 1.48
- **Nonfarm payrolls** [econ:PAYEMS], as of 2026-09-14 (vintage 2026-09-04): 2026-03 158650, 2026-04 158798, 2026-05 158861, 2026-06 158892, 2026-07 158913, 2026-08 159075. Change from the previous month (thousands): 2026-03 214.0, 2026-04 148.0, 2026-05 63.0, 2026-06 31.0, 2026-07 21.0, 2026-08 162.0
- **PCE inflation** [econ:PCEPI], as of 2026-09-14 (vintage 2026-08-26): 2026-02 129.539, 2026-03 130.403, 2026-04 130.946, 2026-05 131.576, 2026-06 131.454, 2026-07 131.659. Percent change from 12 months earlier: 2026-02 2.87, 2026-03 3.54, 2026-04 3.8, 2026-05 4.11, 2026-06 3.72, 2026-07 3.7
- **Core PCE inflation** [econ:PCEPILFE], as of 2026-09-14 (vintage 2026-08-26): 2026-02 128.961, 2026-03 129.343, 2026-04 129.681, 2026-05 130.147, 2026-06 130.338, 2026-07 130.658. Percent change from 12 months earlier: 2026-02 3.05, 2026-03 3.25, 2026-04 3.33, 2026-05 3.46, 2026-06 3.34, 2026-07 3.34
- **Unemployment rate** [econ:UNRATE], as of 2026-09-14 (vintage 2026-09-04): 2026-03 4.3, 2026-04 4.3, 2026-05 4.3, 2026-06 4.2, 2026-07 4.1, 2026-08 4.1

## Minutes of the previous meeting [fed:minutes-2026-07-29]

### Policy discussion (always included in full)
- "In their consideration of monetary policy at this meeting, most participants supported maintaining the current target range for the federal funds rate." [fed:minutes-2026-07-29]
- "Participants generally thought that the information that would accumulate in the intermeeting period could provide more clarity, and correspondingly reduce uncertainty, about the inflation outlook." [fed:minutes-2026-07-29]
- "Participants generally observed that economic activity had continued to expand at a solid pace and that labor market conditions appeared stable." [fed:minutes-2026-07-29]
- "Participants noted that inflation remained elevated relative to the Committee's 2 percent objective, in part reflecting price increases associated with supply shocks in certain sectors, including energy." [fed:minutes-2026-07-29]
- "Several participants favored an increase of 25 basis points in the target range at this meeting." [fed:minutes-2026-07-29]
- "These participants remarked that price pressures appeared broad based and judged that the Committee should adopt a more restrictive policy stance to meet its commitment to achieving its price-stability and maximum-employment goals on a sustained basis." [fed:minutes-2026-07-29]
- "With regard to the outlook for monetary policy, participants reiterated that their interpretations of incoming information would be a key component of their deliberations." [fed:minutes-2026-07-29]
- "Many participants assessed that policy tightening would likely be necessary if inflation did not decline." [fed:minutes-2026-07-29]
- "Some participants commented that financial conditions might not currently be sufficiently restrictive to facilitate a return of inflation to 2 percent." [fed:minutes-2026-07-29]
- "Various participants suggested that financial conditions had tightened over the intermeeting period and that this development was partly a reflection of strong economic growth and market expectations that the Committee would adopt a more restrictive policy stance before long." [fed:minutes-2026-07-29]
- "A few of the participants who favored raising the target range for the federal funds rate at this meeting judged that doing so would likely help forestall the need for a steeper and potentially more costly sequence of tightening moves at a later stage." [fed:minutes-2026-07-29]
- "Most participants commented on balance sheet policy." [fed:minutes-2026-07-29]
- "They noted that the findings of the task force on balance sheet policy would be a useful input into Committee deliberations and suggested that future FOMC meetings would provide an opportunity for a comprehensive discussion on the topic." [fed:minutes-2026-07-29]
- "Various participants pointed to particular issues that could be examined." [fed:minutes-2026-07-29]
- "Issues highlighted included considerations related to market functioning and financial stability, the influence of balance sheet policy on monetary and financial conditions, and the appropriate maturity composition of the Federal Reserve's holdings of Treasury securities." [fed:minutes-2026-07-29]
- "Several participants referred to earlier Committee discussions of these issues, and many participants reaffirmed that the primary means of adjusting the stance of monetary policy should be through changes in the target range for the federal funds rate." [fed:minutes-2026-07-29]
- "Various participants noted that their overall assessments of the economy were little changed given the short interval between the June and July meetings." [fed:minutes-2026-07-29]
- "The Chairman observed that six scheduled meetings per year, held roughly every two months, would allow more information to accumulate between meetings than under current practice and provide policymakers and the staff more time to consider strategic monetary policy issues." [fed:minutes-2026-07-29]
- "The Chairman asked for input from the Committee on these issues, but no decisions regarding possible changes in the meeting schedule were made, and the Chairman indicated that any change in practice would not affect the schedule over the balance of 2026." [fed:minutes-2026-07-29]

### Other policy-relevant sentences
- "Across asset classes, inflation compensation moved little in response to higher oil prices, nominal rates rose largely on expectations of higher policy rates, equities were somewhat lower, and the dollar edged up modestly." [fed:minutes-2026-07-29]
- "Market outreach and written responses to the Open Market Desk Survey of Market Expectations (Desk survey) indicated that this decline after the June FOMC meeting was attributable in part to investors' perceptions of the Committee's strong resolve to deliver price stability, as reflected in the June FOMC statement and press conference." [fed:minutes-2026-07-29]
- "Market pricing and outreach indicated that, while investors expected no action at the July FOMC meeting as a base case, the market priced in about a one-in-three chance of an increase in the target range for the federal funds rate." [fed:minutes-2026-07-29]
- "The median respondent to the Desk survey, by contrast, expected no change in the policy rate this year or the next but expected a rate cut in early 2028." [fed:minutes-2026-07-29]
- "Repurchase agreement (repo) rates again went through a brief period of softness earlier in the period and temporarily dragged the effective federal funds rate (EFFR) down 1 basis point." [fed:minutes-2026-07-29]
- "Repo rates recovered quickly, the EFFR returned to its earlier level, and money market rates generally ended the period little changed, on net, and close to the interest rate on reserve balances." [fed:minutes-2026-07-29]
- "Based on data from the consumer and producer price indexes, the staff estimated that total PCE price inflation stepped down to 3.7 percent in June, led by a deceleration in consumer energy prices; core PCE price inflation was estimated to have edged down to 3.3 percent." [fed:minutes-2026-07-29]
- "Staff Review of the Financial Situation Over the intermeeting period, both the market-implied expected path of the federal funds rate and nominal Treasury yields moved up somewhat, in part reflecting FOMC communications that were perceived as more restrictive than expected amid an economic outlook that was little changed." [fed:minutes-2026-07-29]
- "The market-implied policy rate path shifted moderately higher, as did option-implied probability distributions of short-term interest rates." [fed:minutes-2026-07-29]
- "Market-based measures of longer-term inflation compensation and survey-based measures of inflation expectations remained well anchored." [fed:minutes-2026-07-29]
- "Staff Economic Outlook Total inflation was expected to decline over the second half of the year, as retail gasoline prices were forecast to move lower and as core inflation was projected to slow modestly." [fed:minutes-2026-07-29]
- "The unemployment rate was expected to remain close to the staff's estimate of its longer-run rate this year and to edge lower next year, ending slightly below its longer-run rate in 2028." [fed:minutes-2026-07-29]
- "Risks to the inflation forecast were seen as skewed to the upside, with the possibility that inflation would prove to be more persistent than the staff anticipated." [fed:minutes-2026-07-29]
- "They noted that estimates based on available data indicated that, on a 12-month basis, total PCE inflation moved down in June, largely reflecting a sharp drop in energy prices, and that core inflation edged down." [fed:minutes-2026-07-29]
- "Participants judged that their inflation outlooks were highly uncertain and that inflation risks were skewed to the upside." [fed:minutes-2026-07-29]
- "Many participants highlighted the possibility that, after several years of inflation above 2 percent, continued elevated inflation rates could begin to affect inflation expectations and wage- and price-setting decisions." [fed:minutes-2026-07-29]
- "A few participants noted some lingering signs of softness in the labor market, including the low job-finding rate and the persistently elevated long-term unemployment rate." [fed:minutes-2026-07-29]
- "Some participants remarked that overall nominal wage growth was moderate and consistent with inflation moving toward 2 percent, but a few mentioned upside risks to wage growth going forward." [fed:minutes-2026-07-29]

## The Chair's recent communications (Kevin Warsh)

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

### 2026-07-29 · press conference
Stance and key sentences:
- "Today, as you know, our Committee decided to vote by a 9-to-3 vote to maintain the target range for the federal funds rate at 3½ to 3¾ percent." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "You’ve heard this before, but we will deliver price stability." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "We’ll be continuing to watch that market information—see how it responds to incoming events—and that can help inform our decisionmaking when we meet in seven or eight weeks." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "Yeah, so I’m going to let the—I’ll let the dissenters speak for themselves." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "Again, when you’ve achieved the other side of your mandate and you see underlying inflation falling, he’s more inclined to loosen policy." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "But if we’re trying to land the plane and deliver 2 percent inflation and we take a very useful source of information and we get it all fogged up by giving it our own forecast—by providing rolling commentary—I can assure you that we’re going to have less information—less ability to land the plane successfully and deliver price stability." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "We’re just trying to make sure that that source of information is as direct and unfiltered as possible." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
Conclusion (always included):
- "If, as the Fed has long held, interest rate policy should be its primary monetary policy instrument, how much accommodation are we getting from the balance sheet?" [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "In all of this, our work is advancing at the Fed." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "And in this consequential time, we know how very much depends on getting the right answers." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]
- "Of course, you’ve all arrived with questions of your own, so let’s turn to them now." [speech:warsh:2026-07-29:fomcpresconf20260729-pdf]

### 2026-07-14 · testimony
Stance and key sentences:
- "This was the focus of our June meeting, at which we decided to hold the target range for the federal funds rate at 3-1/2 to 3-3/4 percent." [speech:warsh:2026-07-14:warsh20260714a-htm]
- "Finally, the task force on inflation frameworks will examine the drivers of inflation and weigh a range of ideas for delivering price stability." [speech:warsh:2026-07-14:warsh20260714a-htm]
Conclusion (always included):
- "It's been a privilege to return to the Fed and to work again with so many talented and dedicated people I'm fortunate to call my colleagues." [speech:warsh:2026-07-14:warsh20260714a-htm]
- "I can report to you that we intend to be fit for purpose and focused on the future." [speech:warsh:2026-07-14:warsh20260714a-htm]
- "We are the Federal Reserve, and we are as determined as ever to fulfill the mission that Congress has given us." [speech:warsh:2026-07-14:warsh20260714a-htm]
- "Thank you, and I welcome your questions." [speech:warsh:2026-07-14:warsh20260714a-htm]

### 2026-06-17 · press conference
Stance and key sentences:
- "I am pleased to report that members of the FOMC are unambiguous and unanimous: This Committee will deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "The median participant judges that the appropriate federal funds rate to be at 3.8 percent at the end of this year and 3.6 at the end of next." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "And, if I look at the housing markets as one example, Fed policy isn’t the, the single determinant of the state of the housing market, but broadly I would say, there, Fed policy appears to be somewhat restrictive." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "That’s perhaps a function of different transmission mechanisms of monetary policy, whether monetary policy is coming from our interest rate tool or our balance sheet tool." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "That paragraph goes on to say, but to be clear, the Fed’ll deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "And so what you heard from the Committee today is, we’ve got some work to do on this price-stability front." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "Commitment we made was to deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
Conclusion (always included):
- "It’ll survey the pace, the reach, the economic impact of new general-purpose technologies, including AI, and explore the implications for the Fed in pursuit of our employment and inflation mandates." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "You’ll hear quite a bit more about these task forces and this overall initiative in the coming weeks." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "Enough for now to make a simple statement—each task force will serve an objective shared by everyone in the System, shared by everyone around that table that I sat with over the last couple of days: a Federal Reserve that is clear eyed about its mission, fit for purpose, and focused on the future." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]
- "And with that, I appreciate your attention." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]

## Each voter's latest policy signal

- **Kevin Warsh** (2026-08-28): "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment." [speech:warsh:2026-08-28:warsh20260828a-htm] "But in tracking underlying inflation, wage growth has not proven a reliable indicator of future inflation for a very long time.18 To try to gauge underlying inflation, I find it instructive to disaggregate the 199 individual components of the PCE price measure." [speech:warsh:2026-08-28:warsh20260828a-htm] "Especially in light of recent developments, it is a credit to the Fed as an institution—and consistent with the best of the Fed's traditions—that market prices show confidence that we will deliver price stability." [speech:warsh:2026-08-28:warsh20260828a-htm]
- **John C. Williams** (2026-07-15): "Other labor market measures—including job openings, unemployment insurance claims, and job-finding and separation rates—have likewise been stable or have modestly strengthened." [speech:williams:2026-07-15:wil260715] "The current stance of monetary policy is well positioned to do that." [speech:williams:2026-07-15:wil260715] "In assessing the future path of monetary policy, my views, as always, will be based on the evolution of the totality of the data, the economic outlook, and the balance of risks to the achievement of our maximum employment and price stability goals. 1 As measured by the Personal Consumption Expenditures (PCE) Price Index (Bureau of Economic Analysis). 2 Jaison R." [speech:williams:2026-07-15:wil260715]
- **Michael S. Barr** (2026-09-01): "With inflation above target for a protracted period, there is a risk of broader price pressures taking hold, a risk I am watching closely." [speech:barr:2026-09-01:barr20260901a-htm] "At our September FOMC meeting, we will again discuss the outlook for inflation and our policy stance." [speech:barr:2026-09-01:barr20260901a-htm] "If trends in the data give me some confidence that inflation is moderating on a path to 2 percent, then I think we can take a bit more time to assess our policy stance." [speech:barr:2026-09-01:barr20260901a-htm] "However, if inflation appears not to be moderating sufficiently, then I think we should act decisively to raise rates." [speech:barr:2026-09-01:barr20260901a-htm] "Now, turning back to the topic at hand, my interest in financial inclusion predates my time at the Federal Reserve and has been an important part of my life's work over the past three decades." [speech:barr:2026-09-01:barr20260901a-htm]
- **Michelle W. Bowman** (2026-07-14): "It is also important that lower-risk uses of AI receive an appropriately calibrated supervisory and regulatory touch." [speech:bowman:2026-07-14:bowman20260714a-htm] "Financial institutions should leverage their existing risk-management frameworks, adding appropriate enhancements and controls tailored to the specific risks that each AI application presents." [speech:bowman:2026-07-14:bowman20260714a-htm]
- **Lisa D. Cook** (2026-08-05): "As I have described, inflation is too high, and I consider the risks to the inflation side of the dual mandate higher than the risks to the employment side at this point." [speech:cook:2026-08-05:cook20260805a-htm] "Still, I would support an increase, if it becomes necessary to bring inflation down." [speech:cook:2026-08-05:cook20260805a-htm] "Thus, while we might be able to afford to wait for longer in a different environment, we do not have that luxury in this one." [speech:cook:2026-08-05:cook20260805a-htm]
- **Philip N. Jefferson** (2026-07-16): "If AI indeed raises the neutral rate, then for any given level of the federal funds rate, policy effectively becomes more accommodative." [speech:jefferson:2026-07-16:jefferson20260716a-htm] "Conversely, if AI-related developments cause r* to decline, policy effectively becomes more restrictive." [speech:jefferson:2026-07-16:jefferson20260716a-htm] "Policymakers must remain attentive to developments to ensure that the stance of monetary policy remains appropriately calibrated and to help the economy smoothly transition to a new equilibrium." [speech:jefferson:2026-07-16:jefferson20260716a-htm] "That said, in a scenario where actual inflation does not start to cool down soon, I believe that it could be appropriate to reconsider our current policy stance to ensure we fulfill our commitment to deliver price stability." [speech:jefferson:2026-07-16:jefferson20260716a-htm] "Fortunately, our current policy stance leaves us well positioned to respond to economic developments based on the incoming data, the evolving outlook, and the balance of risks." [speech:jefferson:2026-07-16:jefferson20260716a-htm]
- **Anna Paulson** (2026-05-19): "Some projects are being put on hold until there's more clarity." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference] "I want to be clear: I believe monetary policy is in a good place now." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference] "However, I think it is healthy that market participants have taken on board scenarios where the funds rate remains unchanged for an extended period, as well as scenarios where further tightening becomes necessary." [speech:paulson:2026-05-19:260519-2026-financial-markets-conference]
- **Jerome H. Powell** (2026-05-31): 
- **Christopher J. Waller** (2026-09-03): "If this continues in the data due over the next two weeks, I would be inclined to support holding the target for the federal funds rate at its current setting." [speech:waller:2026-09-03:waller20260903a-htm] "But there continues to be considerable uncertainty about how military conflicts, trade policy, and artificial intelligence (AI) will affect prices and economic activity." [speech:waller:2026-09-03:waller20260903a-htm] "If the incoming data for August show this improvement has been fleeting, then it may be appropriate to raise the policy rate when the FOMC meets on September 15 and 16." [speech:waller:2026-09-03:waller20260903a-htm] "After a description of my outlook for the economy and monetary policy, I will offer some thoughts on how I communicate those views to the public." [speech:waller:2026-09-03:waller20260903a-htm] "This type of communication is most warranted when the policy rate is at the effective lower bound and additional communication is needed to guide market expectations.4 For example, by September 2021 it was clear to me that we needed to raise the policy rate to deal with accelerating inflation." [speech:waller:2026-09-03:waller20260903a-htm]
- **Beth M. Hammack** (2026-07-31): "At this week’s meeting of the Federal Open Market Committee (FOMC), I dissented in favor of raising the federal funds rate." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote] "In my view, now is the time for the FOMC to act to speed the return of PCE inflation to our 2 percent objective and deliver on our commitment to price stability for the American people." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote] "Given the stability of the labor market, with the unemployment rate near my estimate of maximum employment, I view high inflation as the more pressing problem." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- **Neel Kashkari** (2026-07-31): "I dissented against the FOMC’s policy action this week because I preferred to raise the target range for the federal funds rate by 0.25 percentage point." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "The economy today is in a much, much better place than it was then: Unemployment is lower and inflation is much lower." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "But to manage against the risk that high inflation could become entrenched, I would rather tighten policy incrementally as we gather more data on the path of inflation and employment." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "If inflation remains elevated, in my view, a potential series of small policy moves would be better than waiting and eventually concluding that even bolder actions were necessary." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "On the other hand, if inflation durably fades, a strategy of small policy steps would allow the FOMC to slow or pause subsequent adjustments without unnecessary impact on the real economy." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- **Lorie K. Logan** (2026-07-31): "Even after accounting for productivity gains and temporary supply shocks, inflation appears to be trending toward the mid-2’s, not all the way to 2 percent, and the risks are to the upside." [speech:logan:2026-07-31:nr260731dissent] "The FOMC’s policy framework, as described in the statement on longer-run goals and monetary policy strategy, also calls for a balanced approach to our Congressionally established price stability and maximum employment mandates." [speech:logan:2026-07-31:nr260731dissent] "To better balance the outlook and risks for the Fed’s dual mandate goals, I would have preferred to increase interest rates by one-quarter percentage point at this week’s meeting." [speech:logan:2026-07-31:nr260731dissent]

Simulation inputs — quotes are public statements; the simulation's own text is not.

# Evidence digest — Beth M. Hammack

Snapshot `2026-09-16`. Verbatim sentences selected mechanically (D25); each cites its item id.

Newest own item: 2026-07-31 (36 days before the Fed-communication cutoff 2026-09-05) — **STALE: more than a month before the cutoff; treat the current view as inferred**.

### Key stance statements (strongest, newest first)
- 2026-07-31: "At this week’s meeting of the Federal Open Market Committee (FOMC), I dissented in favor of raising the federal funds rate." [speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]
- 2026-06-02: "While higher inflation usually calls for more restrictive monetary policy, a softer labor market usually calls for more accommodative monetary policy." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- 2026-06-02: "If inflation persists at an elevated rate, then more restrictive monetary policy could well be needed to bring inflation back to 2 percent in a timely fashion." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- 2026-06-02: "In this case, policy could remain on hold for some time to balance weaker prospects for the labor market with elevated inflation." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- 2026-03-06: "Under my base case, I think policy should be on hold for quite some time as we see evidence that inflation is coming down and the labor market stabilizes further." [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar]
- 2026-02-10: "At this point, I believe monetary policy is in a good place to stay on hold as we assess the incoming data and weigh if, and how, policy may need to adjust further." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]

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
- "New Zealand was the pioneer, establishing the world’s first formal inflation targeting framework in 1989.2 The logic was straightforward: if the public knows where inflation is supposed to go, they can plan accordingly, hold the central bank accountable, and help keep inflation anchored through their own expectations." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "The third consideration is the role of credibility and inflation expectations.7 FOMC communications anchor inflation expectations, and these expectations affect the decisions that shape actual inflation outcomes: in other words, what you think will happen to prices matters." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "While higher inflation usually calls for more restrictive monetary policy, a softer labor market usually calls for more accommodative monetary policy." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "In this case, policy could remain on hold for some time to balance weaker prospects for the labor market with elevated inflation." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "Alternatively, a sharper downturn in spending and the labor market could warrant a more accommodative stance of policy, although I see this as less likely." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "If inflation persists at an elevated rate, then more restrictive monetary policy could well be needed to bring inflation back to 2 percent in a timely fashion." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "There is an additional risk from inflation that bears watching." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "But if recent trends continue, it may soon be appropriate to act." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
- "Based on the data, I’m more concerned about the growing risks of persistently elevated inflation than the risks to full employment and also that monetary policy may not be sufficiently restrictive to bring inflation down to 2 percent." [speech:hammack:2026-06-02:sp-20260602-it-takes-two-to-make-an-economy-go-right]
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
- "To date, I hear from market participants that while investors may be reducing the proportion of dollar assets in their portfolios, they are still at a neutral or overweight level." [speech:hammack:2026-03-06:sp-20260306-on-the-safe-haven-status-of-the-dollar]

### 2026-02-10 · speech · Recipe for a Thriving US Economy: Strong Banks, Patient Policy, and an Independent yet Acc
- "It’s appropriate to ease rules that have unnecessarily curtailed de novo entry." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "At this point, I believe monetary policy is in a good place to stay on hold as we assess the incoming data and weigh if, and how, policy may need to adjust further." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "Businesses tell us they are expecting some firming in activity, and bankers in our District say projects that were on hold last year are starting to move forward." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "If we see progress on both sides of our mandate, that tells me that our policy rate is already at the right setting and that we should hold it there." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]
- "Rather than trying to fine tune the funds rate, I’d prefer to err on the side of patience as we assess the impact of recent rate reductions and monitor how the economy performs." [speech:hammack:2026-02-10:sp-20260210-recipe-for-a-thriving-us-economy]

### 2025-11-20 · speech · Opening Remarks
- "Lowering interest rates to support the labor market risks prolonging this period of elevated inflation, and it could also encourage risk-taking in financial markets." [speech:hammack:2025-11-20:sp-20251120-financial-stability-conference]
- "Sometimes cutting rates is described in risk-management terms as taking out insurance against a more severe slowdown in the labor market." [speech:hammack:2025-11-20:sp-20251120-financial-stability-conference]
