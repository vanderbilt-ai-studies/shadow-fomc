# RUN PACKET — barr — snapshot `2026-12-09-early`

MODE = standalone. Meeting has an SEP: yes. Cutoffs: Fed communication 2026-11-28, data 2026-11-28.


# Michael S. Barr — Shadow FOMC member skill

## Profile

- `profile_version`: 2026-11-14
- `evidence_through`: 2026-09-01 (built only from items before the September 2026 cutoff of Sep 5; D1)
- `evidence_status`: normal (8 economy items in the September window)
- Role: Member of the Board of Governors (former Vice Chair for Supervision); a permanent voter.

### What he weighs
- Persistence of inflation and the risk it becomes entrenched: "The longer inflation remains above 2 percent, the
  greater the risk that it becomes entrenched in expectations, making it harder to achieve the FOMC's goal"
  [speech:barr:2026-03-26:barr20260326a-htm]; "With inflation above target for a protracted period, there is a
  risk of broader price pressures taking hold" [speech:barr:2026-09-01:barr20260901a-htm].
- Near-term expectations after supply shocks [speech:barr:2026-03-26:barr20260326a-htm].
- Financial stability and bank resilience (a long-standing focus; his dissents have been on Board regulatory
  actions, not on monetary policy) [speech:barr:2026-03-26:barr20260326a-htm].

### Reaction function
- In early 2026, holding was appropriate: "it will likely be appropriate to hold rates steady for some time as we
  assess incoming data, the evolving outlook, and the balance of risks" [speech:barr:2026-02-17:barr20260217a-htm].
- By September he set an explicit trigger in both directions: "If trends in the data give me some confidence that
  inflation is moderating on a path to 2 percent, then I think we can take a bit more time to assess our policy
  stance" and "if inflation appears not to be moderating sufficiently, then I think we should act decisively to
  raise rates" [speech:barr:2026-09-01:barr20260901a-htm].
- Supported the 2025 cuts as moving policy "a bit closer toward neutral" [speech:barr:2025-10-09:barr20251009a-htm].

### Dissent pattern
- No monetary-policy dissents in the vote records [fed:vote-record-2025-09-17] [fed:vote-record-2025-10-29] [fed:vote-record-2025-12-10] [fed:vote-record-2026-01-28] [fed:vote-record-2026-03-18] [fed:vote-record-2026-04-29] [fed:vote-record-2026-06-17] [fed:vote-record-2026-07-29]. Votes with the Committee; his conditional trigger tells
  you which way he leans when the Chair's proposal is a close call.

### Limitations
- Many of his speeches are on regulation, AI, and inequality; his monetary-policy view rests on a few items.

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

# Evidence digest — Michael S. Barr

Snapshot `2026-12-09-early`. Verbatim sentences selected mechanically (D25); each cites its item id.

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
