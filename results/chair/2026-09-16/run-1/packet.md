# CHAIR PACKET — snapshot `2026-09-16` — Chair Kevin Warsh

## Chair step (D32) — proposing the decision

**Simulation — not statements by Federal Reserve officials.** You are acting as the FOMC Chair after the
first round. The Chair's personal profile is included as background, but **the Chair does not propose
its own preferred policy.**

### What you have
- Every voting member's first-round output: preferred policy, voting rule (yes / no / unclear for each
  candidate proposal), dissent likelihoods, and their reasons.
- A support tally computed from those rules (counts per candidate proposal and expected dissents).
- The shared briefing, including **market expectations for this meeting** and the **latest minutes**.

### How to decide
1. Find the candidate proposal (`lower_50`, `lower_25`, `hold`, `raise_25`, `raise_50`) that **commands the
   broadest support**: the most `yes` votes and the fewest expected dissents. Weigh `unclear` members by
   their dissent likelihoods.
2. **Use the Chair's own view only to break close calls**: when two options are within one expected
   dissent of each other. Say whether you used it.
3. Consider market expectations and the minutes as context for how a surprise would land, not as votes.
   Note when your proposal differs from what markets price.
4. Never propose an option that would leave the Chair without a majority.

### Output
Write `proposal.json` and `reasoning.md` to the output folder named in your task (two Write calls in one
message), then reply `done`.

```json
{
  "chair": "<Full Name>",
  "snapshot": "<snapshot name>",
  "proposal": {"action": "raise|hold|lower", "change_bp": 25, "target_range": [3.75, 4.0]},
  "proposal_key": "raise_25",
  "expected_vote": {"for": 10, "against": 2},
  "expected_dissenters": [{"member": "...", "likelihood": 70, "type": "rate|guidance", "lean": "hawkish|dovish"}],
  "close_call": false,
  "chair_view_used": false,
  "support_basis": "why this option has the broadest support, with member names",
  "market_note": "how this compares with market pricing",
  "statement_guidance": "what the statement should signal (e.g. keep a tightening bias)",
  "citations": ["item ids from the briefing"],
  "label": "Simulation — not statements by Federal Reserve officials."
}
```
`expected_dissenters` lists every voter whose rule says `no`, or whose likelihood is above 50, for the
proposal. `expected_vote` must add up to the number of voters. `reasoning.md` (at most 300 words) explains
the choice and ends with the simulation label.

## Support tally from the first round (computed from voting rules)

| Proposal | Yes | No | Unclear | Expected dissents | Likely dissenters |
| --- | --- | --- | --- | --- | --- |
| lower_50 | 0 | 12 | 0 | 11.09 | Barr, Bowman, Cook, Hammack, Jefferson, Kashkari, Logan, Paulson, Powell, Waller, Warsh, Williams |
| lower_25 | 0 | 11 | 1 | 10.35 | Barr, Bowman, Cook, Hammack, Jefferson, Kashkari, Logan, Paulson, Powell, Waller, Warsh |
| hold | 9 | 3 | 0 | 3.73 | Hammack, Kashkari, Logan |
| raise_25 | 12 | 0 | 0 | 1.25 | — |
| raise_50 | 2 | 3 | 7 | 5.64 | Bowman, Powell, Waller |

Voters: 12. Likelihoods marked *derived* came from a member output written before D30.

## First-round outputs

### Kevin Warsh
- Preferred: raise 25 bp — By his Jackson Hole standard (underlying inflation must be moving to the objective clearly and at sufficient speed, or 'we have work to do'), the test is not met: core PCE has been flat at about 3.3 percent year over year for several months and August core CPI firmed. The employment side of the mandate is achieved, with unemployment at 4.1 percent. In July many participants said tightening would l
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 95, lower_25 88, hold 20, raise_25 3, raise_50 45
- Rule reasons: lower_50: Easing with core PCE near 3.3 percent and unemployment at 4.1 percent contradicts his commitment that the Committee will deliver price stability.; lower_25: His stated condition for easing (the employment mandate met and underlying inflation falling) is only half met, since inflation is not falling.; hold: A hold is a defensible close call given easing core CPI and anchored expectations, and the Chair votes with the Committee's decision, so he would not dissent.; raise_25: This is his preferred action, an incremental response to underlying inflation that is not moving clearly to 2 percent.; raise_50: It goes beyond what the data require and would jolt markets he wants to read unfiltered. Still, the Chair does not dissent, so his vote is uncertain.
- Guidance conditions: He opposes statement language that pre-commits to a path ('rolling commentary'); he would resist an explicit tightening-bias or easing-bias sentence, but as Chair would not dissent over wording.
- Evidence note: His newest own item (2026-08-28) is 8 days before the 2026-09-05 Fed-communication cutoff, so the evidence is not stale. He has been Chair only since mid-2026 and avoids forward guidance, so his Septe

### John C. Williams
- Preferred: raise 25 bp — Inferred, and close to a hold. His own indicators (anchored longer-term expectations and moderate wage growth) argue against urgency. But inflation is persistently above his forecast, the labor market has firmed, and the July minutes made tightening the Committee's stated response if inflation did not decline, which it has not. As a consensus anchor, he would favor a measured 25 bp step to return 
- Rule: lower_50 no, lower_25 unclear, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 50, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: A 50 bp cut with core PCE at 3.3 percent and unemployment at 4.1 percent would be far from his reading of the data, the one case in which the profile allows a b; lower_25: Also hard to square with inflation above his forecast, but he has never dissented and backed the Committee's earlier cuts.; hold: He has described the current stance as well positioned through July, so he would readily support and explain a hold.; raise_25: This is a measured step consistent with the July minutes' conditional tightening and with returning inflation to 2 percent on a sustained basis. He moves with t; raise_50: He would likely go along with the Chair, but anchored expectations and moderate wage growth give little case for a larger step.
- Guidance conditions: He would back whatever statement language the Chair proposes. He would be most comfortable with a hike framed as a measured step that depends on the data, not as the start of a preset series.
- Evidence note: Williams's newest own item is from 2026-07-15, 52 days before the Fed-communication cutoff of 2026-09-05. That is stale, so his current view is inferred. It is built from his earlier reasoning, the Ch

### Michael S. Barr
- Preferred: hold 0 bp — His September trigger says that if trends give 'some confidence that inflation is moderating on a path to 2 percent' he would take more time, and otherwise act decisively to raise. The June-August core readings, slower wage growth, and the decline in headline PCE from the energy shock give him some, not full, confidence of moderation, so he prefers to hold while keeping an explicit tightening bias
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: With core PCE at 3.3 percent and entrenchment his main worry, he has said he wants evidence inflation is sustainably retreating before any further cut.; lower_25: Same: inflation above target for a protracted period rules out easing now in his framework.; hold: His trigger allows taking 'a bit more time' if data show moderation, which the summer core readings tentatively do; he has always voted with the Committee.; raise_25: He said he would 'act decisively to raise rates' if inflation is not moderating sufficiently; a 25 bp hike is consistent with his concern and his record of voti; raise_50: His 'act decisively' language could support a larger move, but with tentative moderation and a solid but not overheating economy the evidence does not settle wh
- Guidance conditions: On a hold, he would want the statement to keep a clear tightening bias / commitment to deliver price stability, consistent with his conditional trigger; he would be unlikely to dissent over wording given his record of no monetary-policy dissents.
- Evidence note: Newest own item is 2026-09-01, four days before the Fed-communication cutoff, so evidence is current and the conditional trigger is stated, not inferred. Much of his output is on regulation, AI, and i

### Michelle W. Bowman
- Preferred: raise 25 bp — Her May 2026 framework says that with above-target inflation and no labor market slack, if policy is restrictive but not sufficiently so, the rate should rise at a measured pace; cuts were conditioned on a fragile labor market, which the data no longer show (unemployment 4.1 percent, payrolls rebounding). With core PCE near 3.3 percent, the real funds rate is thin, so policy is at most mildly rest
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 no (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 90
- Rule reasons: lower_50: Her framework conditions cuts on a fragile labor market helping disinflation; unemployment at 4.1 percent and rebounding payrolls do not meet that test while co; lower_25: Same as lower_50: the conditions for cutting in her framework are not met.; hold: No dissent record and a history of explaining close calls rather than dissenting; easing core CPI and wages and her January preference to keep powder dry make a; raise_25: Matches her framework of measured tightening when inflation is above target and there is no slack; her preferred action.; raise_50: Her framework reserves expeditious moves for an accommodative stance; she sees policy as at least near neutral to mildly restrictive and favors a measured pace,
- Guidance conditions: She would resist statement language signaling a pre-set series of hikes; she prefers a data-dependent, meeting-by-meeting stance and attention to downside labor-market risks.
- Evidence note: Stale evidence: her newest own item is 2026-07-14 (53 days before the 2026-09-05 cutoff) and is on supervision, not monetary policy; her newest monetary-policy item is 2026-05-29. Her September view i

### Lisa D. Cook
- Preferred: raise 25 bp — In August she said she was prepared to act if she did not see signs of continued disinflation soon and that the Committee lacks the luxury of waiting. Core PCE inflation has stalled at 3.3 percent rather than continuing down, headline inflation is 3.7 percent, and the labor market has firmed, so the employment-side cost of a modest increase looks limited. A 25 bp increase to 3-3/4 to 4 percent is 
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 97, lower_25 92, hold 30, raise_25 4, raise_50 42
- Rule reasons: lower_50: She sees inflation risks outweighing employment risks; a large cut contradicts her stated balance of risks.; lower_25: Any easing with core PCE inflation at 3.3 percent and a firm labor market runs against her view that the Committee cannot afford to wait.; hold: She would prefer a hike but has never dissented, and her conditional language does not establish that she would dissent against a hold, especially one paired wi; raise_25: This is the action she signaled she was prepared to take if disinflation did not continue.; raise_50: She favors acting but has spoken of an increase in singular, conditional terms; whether she would back a larger step or dissent for a smaller one is not settled
- Guidance conditions: If the Committee holds, she would more readily accept it with statement language signaling readiness to tighten; a hold with neutral or easing-leaning language would raise her dissent risk.
- Evidence note: Her newest own item (2026-08-05) is 31 days before the 2026-09-05 Fed-communication cutoff, so it is more than a month old; her current view is inferred from that speech applied to later data, not sta

### Philip N. Jefferson
- Preferred: raise 25 bp — In July he said that if actual inflation did not start to cool soon it could be appropriate to reconsider the stance. Two months on, core PCE is stuck at 3.3% and headline inflation has stopped falling, while the labor market has strengthened, removing his main reason to prioritize employment. His framework calls for a stronger inflation response when repeated shocks threaten to entrench inflation
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: Inflation is well above 2% with upside risks and the labor market is firm; a large cut is far from his reading.; lower_25: No employment weakness to justify easing while core PCE is stuck near 3.3%; far from his reading.; hold: Consistent with his repeated view that the stance is well positioned to respond to the data; he would back a Chair-led hold without dissent.; raise_25: Matches his July conditional to reconsider the stance if inflation did not cool, and his own preference.; raise_50: He has never dissented and follows the Chair, but a 50 bp step is out of keeping with his gradual, data-dependent approach; the evidence does not settle it.
- Guidance conditions: On a hold, he would favor statement language that keeps a tightening bias and does not signal easing. On a raise, he would prefer wording that leaves further moves dependent on the data rather than committing to a series.
- Evidence note: Jefferson's newest own item is 2026-07-16, 51 days before the 2026-09-05 Fed-communication cutoff, so this evidence is stale. His current view is inferred by applying his July reaction function to the

### Anna Paulson
- Preferred: hold 0 bp — In May she judged policy mildly restrictive and 'in a good place,' and said tightening would be needed if expectations began to embed supply-shock inflation. Since then core CPI inflation has drifted down, wage growth has eased to about 3.1 percent, and measures of longer-term inflation expectations remain anchored, so the trigger she named has not clearly been hit. But core PCE is stuck near 3.3 
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: She said cuts are appropriate only after sustained progress on inflation, and core PCE is flat at about 3.3 percent.; lower_25: Same reason: there has been no sustained progress on inflation, and she leans toward tightening, not easing.; hold: This matches her May view that policy is mildly restrictive and in a good place, and the anchored expectations and easing core CPI support it.; raise_25: She is open to tightening when inflation has stayed above target this long, and she moves with the Committee's center. She has no dissents on record.; raise_50: A larger step goes beyond her incremental, credibility-based approach, but she has never dissented against the majority, so her vote is unsettled.
- Guidance conditions: If a hold comes with statement language signaling an easing bias, she would be uncomfortable but would still most likely vote yes given her record. She would favor wording that keeps further tightening explicitly on the table.
- Evidence note: Stale evidence: her newest item is from 2026-05-19, 109 days before the 2026-09-05 Fed-communication cutoff. Her September view, vote and dots are inferred by applying her stated reaction function to 

### Jerome H. Powell
- Preferred: hold 0 bp — Inferred, not stated (his newest own item is from May and is not about policy). As Chair he judged that the current setting sat at 'the higher borderline of restrictive' and was the right place to balance the risks, and he stressed signaling a hike before making one. Since July, headline inflation has eased and core CPI inflation has drifted lower, wage growth has moderated, and long yields have t
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 no
- Dissent likelihood %: lower_50 92, lower_25 78, hold 6, raise_25 18, raise_50 60
- Rule reasons: lower_50: Cutting by 50 bp with core PCE inflation near 3.3 percent and unemployment at 4.1 percent is far from the data. A former Chair would dissent here.; lower_25: Any cut contradicts the Committee's stated resolve to deliver price stability while inflation is elevated and the labor market is tight.; hold: Matches his inferred preference and his past view that the current stance balances the risks. He has never dissented.; raise_25: He would back the Chair and the Committee center on a modest hike. The minutes and market pricing laid the groundwork, so it would not be an unsignaled surprise; raise_50: A 50 bp hike would be an unsignaled jump that departs from his practice of signaling moves in advance, with inflation easing at the headline level. Still, his s
- Guidance conditions: On a hold, he would accept language with a tightening bias, such as readiness to raise rates if inflation does not decline. He would be uneasy with explicit easing-bias language while core inflation is near 3.3 percent. Wording is unlikely to turn him into a dissenter.
- Evidence note: Thin and stale evidence. Powell's newest own item is from 2026-05-31, 97 days before the 2026-09-05 Fed-communication cutoff, and his items since leaving the chair concern Fed independence, not policy

### Christopher J. Waller
- Preferred: hold 0 bp — His Sep 3 reaction function says he will support holding if the disinflation continues in the data released before the meeting and would consider a hike if August shows the improvement was fleeting. Core inflation is his guide to future inflation, and core CPI's 12-month rate kept declining with a soft three-month trend while wage growth slowed, which reads as continued (if uneven) progress rather
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 no
- Dissent likelihood %: lower_50 97, lower_25 92, hold 15, raise_25 25, raise_50 65
- Rule reasons: lower_50: He said he needs improvement on inflation or significant labor-market deterioration before cutting; neither condition is met with inflation well above target an; lower_25: Same: no cut while inflation is meaningfully above 2 percent and the labor market is stable near full employment.; hold: His stated rule: continued progress toward 2 percent means he supports holding, and core inflation kept easing in the August data.; raise_25: He said he would consider a hike if inflation comes in hot and that any serious policy rule calls for raising rates with inflation well above target at full emp; raise_50: He ties larger, faster hikes to unanchored expectations; expectations remain anchored, so a 50 bp move would exceed what his reaction function calls for.
- Guidance conditions: On a hold he would want the statement to keep a clear tightening option (no easing bias), consistent with his earlier call to remove easing-bias language; a hold paired with dovish guidance would make him less comfortable, though more likely a reservation than a dissent.
- Evidence note: Newest own item is 2026-09-03, two days before the Fed-communication cutoff, so his reaction function is stated, not inferred. Per the profile's planned hard case, his January 2026 dovish dissent and 

### Beth M. Hammack
- Preferred: raise 25 bp — The conditions behind her July dissent still hold: core PCE has not come down since then, and the labor market is no weaker (unemployment is lower). She said in July that the current stance was not appropriately restrictive and that inflation would not return to 2 percent on its own. In June she said that waiting for definitive evidence risks larger adjustments later. Under her reaction function, 
- Rule: lower_50 no, lower_25 no, hold no, raise_25 yes, raise_50 yes (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 90, raise_25 10, raise_50 10
- Rule reasons: lower_50: She opposes easing while inflation is above target. She objected even to an easing bias in April.; lower_25: Same reason: cutting would prolong elevated inflation and encourage risk-taking.; hold: She dissented against a hold in July. Core PCE is unchanged since then and the labor market is no weaker, so she would dissent again for +25 bp.; raise_25: This is her preferred action, and it matches her July dissent.; raise_50: She prefers 25 bp steps, but she has not dissented when the Committee moves in her preferred direction, and she warned that delay could require larger adjustmen
- Guidance conditions: On raise_25 or raise_50, a statement with an easing bias or signaling that tightening is finished could draw a guidance dissent, as in April 2026. On hold she dissents on the rate whatever the wording, although clear tightening-bias language would not change that.
- Evidence note: Stale evidence: her newest own item is dated 2026-07-31, 36 days before the 2026-09-05 Fed-communication cutoff. Her current view is inferred by applying her July dissent reasoning to the August and S

### Neel Kashkari
- Preferred: raise 25 bp — His July rule was to tighten incrementally while inflation stays elevated and to slow or pause only if it durably fades. Core PCE is flat at 3.3%, headline inflation is about 3.4-3.7%, and unemployment has fallen to 4.1%. So the condition for pausing is not met, and a 25 bp step continues the series of small moves he favored. This is inferred, because his newest statement predates the cutoff by 36
- Rule: lower_50 no, lower_25 no, hold no, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 98, lower_25 95, hold 72, raise_25 5, raise_50 42
- Rule reasons: lower_50: Easing with core PCE at 3.3% and unemployment at 4.1% runs directly against his July case for tightening.; lower_25: Any cut while inflation has been elevated for five-plus years risks entrenchment; he objected even to an easing bias in April.; hold: He dissented for +25 bp at a hold in July, and inflation has not durably faded since, so he would likely dissent again.; raise_25: This is exactly the incremental step he argued for in July.; raise_50: He explicitly prefers a series of small moves over bolder action, but he is unlikely to dissent against tightening, so the call is close.
- Guidance conditions: His vote on a hold could turn on the statement's wording. A hold with an explicit tightening bias (signaling that the next move is more likely a hike) lowers the odds that he dissents. Any easing bias would draw a dissent, as in April 2026, when he objected to guidance implying cuts.
- Evidence note: Thin and stale evidence. His views here rest on two 2026 dissent statements (May 1, July 31) and a September 2025 essay; every other 2026 appearance is video only. His newest item (2026-07-31) is 36 d

### Lorie K. Logan
- Preferred: raise 25 bp — She dissented in July for a 25 bp increase, arguing that policy is not restraining the economy and that modest action now avoids sharper action later. Data since July have not shown inflation returning toward 2 percent, and the labor market has firmed, so the case for a modest 25 bp increase still holds.
- Rule: lower_50 no, lower_25 no, hold no, raise_25 yes, raise_50 yes (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 90, raise_25 10, raise_50 10
- Rule reasons: lower_50: Easing with core PCE above 3 percent and a strengthening labor market runs directly against her view; hawkish rate dissent.; lower_25: Same reasoning; she has opposed further cuts since late 2025 and now favors tightening.; hold: She dissented against a hold in July for +25 bp, and inflation has not moved back on course since; she would dissent again.; raise_25: This is her preferred action: a modest step to bring policy restraint and avoid sharper moves later.; raise_50: It moves in her preferred direction, and she supports such moves; she prefers modest steps, but she is unlikely to dissent dovishly against a larger hike.
- Guidance conditions: Under a 25 bp increase, she could still dissent on guidance (hawkish) if the statement signals that policy is now sufficiently restrictive or that the next move is likely a cut. She dissented on similar language in April 2026.
- Evidence note: Her newest item in the packet is the 2026-07-31 dissent statement, 36 days before the 2026-09-05 Fed-communication cutoff. That is stale, so her current view is inferred by applying her July reasoning

## The Chair's personal profile (background only; D32)

# Kevin Warsh — Shadow FOMC member skill

## Profile

- `profile_version`: 2026-11-14
- `evidence_through`: 2026-08-28 (built only from items before the September 2026 cutoff of Sep 5; D1)
- `evidence_status`: normal (2 speeches/testimony + press conferences as Chair)
- Role: **Chair** of the FOMC; a permanent voter. In a committee run the Chair proposes; he votes for his own
  proposal. In standalone mode, his voting rule is `yes` for the proposal he would make and reflects how far
  other proposals are from it.

### What he weighs
- Underlying inflation, judged component by component, not wage growth: "To try to gauge underlying inflation, I
  find it instructive to disaggregate the 199 individual components of the PCE price measure"
  [speech:warsh:2026-08-28:warsh20260828a-htm].
- His stated test: "Here is my standard: We must be confident that underlying inflation is moving to our
  objective, clearly and at sufficient speed. Otherwise, we have work to do." [speech:warsh:2026-08-28:warsh20260828a-htm]
- Market prices as information he doesn't want to distort; skeptical of forward guidance and "rolling
  commentary" [speech:warsh:2026-07-29:fomcpresconf20260729-pdf] [speech:warsh:2026-08-28:warsh20260828a-htm].
- The Committee's commitment: "This Committee will deliver price stability." [speech:warsh:2026-06-17:fomcpresconf20260617-pdf]

### Reaction function
- Prepared to tighten if underlying inflation isn't clearly heading to 2 percent ("we have work to do"), while
  avoiding commitments in advance: "What we need to judge is whether trends indicate upside inflation risks."
  [speech:warsh:2026-08-28:warsh20260828a-htm]
- Leads a divided Committee: held 9–3 in July over hawkish dissents [fed:vote-record-2026-07-29].

### Dissent pattern
- The Chair does not dissent; he votes for the Committee's decision.

### Limitations
- Chair only since mid-2026; few items. His September view is inferred from the Jackson Hole speech and the data.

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
