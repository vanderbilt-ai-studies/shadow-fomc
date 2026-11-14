# CHAIR PACKET — snapshot `2026-10-28` — Chair Kevin Warsh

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
| lower_25 | 0 | 11 | 1 | 10.33 | Barr, Cook, Hammack, Jefferson, Kashkari, Logan, Paulson, Powell, Waller, Warsh, Williams |
| hold | 9 | 2 | 1 | 3.42 | Hammack, Logan |
| raise_25 | 12 | 0 | 0 | 1.0 | — |
| raise_50 | 2 | 1 | 9 | 4.97 | Waller |

Voters: 12. Likelihoods marked *derived* came from a member output written before D30.

## First-round outputs

### Kevin Warsh
- Preferred: raise 25 bp — His Jackson Hole standard is that the Committee must be confident underlying inflation is moving to target clearly and at sufficient speed, otherwise there is work to do; core PCE stalled near 3 percent and a hot September CPI fail that test. He was hard pressed to call financial conditions restrictive, most participants in September saw another increase as likely appropriate by year end, and he p
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 95, lower_25 88, hold 15, raise_25 3, raise_50 40
- Rule reasons: lower_50: Easing with core inflation near 3 percent and risks tilted up contradicts his commitment that the Committee will deliver price stability.; lower_25: Any cut reverses September's hike before underlying inflation has moved toward 2 percent; far from his preferred setting.; hold: Not his preference, but a pause to gather data after September's hike is within reach of his view and the Chair votes with the Committee; he would not dissent.; raise_25: His preferred action: another incremental step because underlying inflation is not clearly falling and financial conditions are not restrictive.; raise_50: Consistent in direction, but a larger step than the data clearly require and a strong signal he would rather not send; it could also overshoot given soft payrol
- Guidance conditions: He dislikes forward guidance and rolling commentary; he would resist statement language that pre-commits to further hikes or signals an end to tightening, preferring meeting-by-meeting language.
- Evidence note: Stale evidence: the packet flags his newest own item as 2026-08-28, 50 days before the 2026-10-17 Fed-communication cutoff; the 2026-09-16 press conference is his latest on-record communication and th

### John C. Williams
- Preferred: hold 0 bp — After the September increase he said there is no need for urgency and time to gather more information, and that one further upward adjustment may be appropriate late this year if the economy evolves as he forecasts. Mixed data since then (soft payrolls, a higher unemployment rate, slowing wages, core CPI still near 2.6 percent, anchored expectations) argue for waiting to December rather than movin
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: Easing with inflation 'unquestionably too high' and the Committee having just tightened is far from his reading; would dissent.; lower_25: Same: reversing the September increase contradicts his stated view that a further increase, not a cut, may be appropriate.; hold: Matches his 'no need for urgency' and wait-for-more-data framing; as Vice Chair he would explain it as the Committee's stance.; raise_25: He has said one further 25 bp increase may be appropriate late this year; he would support it if the Chair proposes it now.; raise_50: Larger than the single further adjustment he outlined, but he has never dissented against leadership; evidence does not settle it.
- Guidance conditions: Comfortable with a hold paired with statement language leaving a further increase open; he would not object to tightening-bias wording consistent with 'one further upward adjustment may be appropriate late this year'.
- Evidence note: Newest own item is 2026-09-29, 18 days before the Fed-communication cutoff, so evidence is current, not stale. The Chair's latest communication in the packet is the 2026-09-16 press conference, so the

### Michael S. Barr
- Preferred: hold 0 bp — The September increase was the 'recalibration' he called for when inflation was not moderating sufficiently. Six weeks later the evidence is mixed: core PCE is flat near 3 percent rather than rising, wage growth is slowing, and payroll growth has softened, while the September CPI jump looks partly energy-driven. Under his own conditional rule he can take a bit more time to assess, but with a clear
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: Easing with inflation well above target and upside risks would contradict his concern about entrenchment; he would dissent.; lower_25: Same: no case for easing while core inflation is stuck near 3 percent and risks are tilted up.; hold: Consistent with his rule to take a bit more time when the data are mixed, right after a September increase.; raise_25: Consistent with his pledge to 'act decisively' if inflation is not moderating sufficiently, and with his record of never dissenting on monetary policy; he would; raise_50: His hawkish trigger could justify it, but softer payrolls and flat core PCE make a 50 bp step hard to square with his evidence; the record doesn't settle it.
- Guidance conditions: On a hold, he would want the statement to keep a clear tightening bias, signalling readiness to raise further if inflation does not moderate. A hold paired with neutral or easing language would sit less comfortably, though given his record he would still likely vote yes.
- Evidence note: His newest own item is 2026-09-29, 18 days before the 2026-10-17 Fed-communication cutoff, so his evidence is not stale. He has made no direct statement on the October decision, so his October prefere

### Michelle W. Bowman
- Preferred: hold 0 bp — Her May framework supports withdrawing accommodation when policy is near neutral and inflation is above target, which is why she joined the September hike. That framework also says that once policy is restrictive, further restraint should come at a measured pace. With September payrolls weak, unemployment up to 4.2%, wages slowing and long yields near 5% adding restraint, she would prefer to hold 
- Rule: lower_50 no, lower_25 unclear, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 50, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: With inflation above 3% and policy only just above neutral, a large cut contradicts her own framework; she would dissent.; lower_25: She leans toward protecting the labor market and has never dissented, but a cut one meeting after a hike, with core PCE near 3%, does not fit her May framework.; hold: This is her preferred action: pause to assess the September hike against softening labor data.; raise_25: She joined the September hike, her framework supports measured removal of accommodation with inflation above target, and she has no record of dissenting.; raise_50: Her framework allows 'expeditious' tightening only when policy is accommodative; with the labor market softening, a 50 bp move goes beyond what she would back, 
- Guidance conditions: She would accept a hold that keeps a tightening bias pointing to December. She would be uncomfortable with wording that commits in advance to further increases regardless of labor market data.
- Evidence note: Her newest own items (2026-10-14 and 2026-10-06) are about bank supervision, not monetary policy. Her newest monetary-policy item is 2026-05-29, more than a month before the 2026-10-17 communication c

### Lisa D. Cook
- Preferred: hold 0 bp — September's 25 bp increase acted on her August condition that she was 'prepared to act' without further disinflation. With that move just made, she would prefer to hold in October and see how it passes through, especially as September payrolls were soft and wage growth is easing. She would keep a clear tightening bias and be ready to support another increase by December if core inflation does not 
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 93, lower_25 82, hold 12, raise_25 8, raise_50 42
- Rule reasons: lower_50: Easing with inflation risks dominant runs against her view that waiting is a luxury this environment does not allow; she warned lower rates could fuel inflation; lower_25: Same reasoning: core inflation is near 3 percent and not clearly falling, so a cut would undercut credibility.; hold: Pausing after a fresh September hike, with a tightening bias, fits her risk-management approach and her unbroken record of supporting the Committee.; raise_25: She said she would support an increase if needed to bring inflation down, and that the labor market can handle higher rates. The September CPI rise supports act; raise_50: A larger step goes beyond her conditional, gradual framing, and payrolls are soft. But she has never dissented and treats inflation risks as dominant, so the ou
- Guidance conditions: On a hold, she would want the statement to keep signalling that inflation remains elevated and that further firming may be needed; a hold read as an end to tightening would make her less comfortable, though a dissent on guidance alone is unlikely given her record.
- Evidence note: Her newest item (2026-09-30) is 17 days before the 2026-10-17 communication cutoff, so her evidence is not stale. However, her two September items concern rural labor markets and AI and give no explic

### Beth M. Hammack
- Preferred: raise 25 bp — Her October speech says a restrictive stance will be needed to return inflation to 2% in a timely fashion and that persistently elevated inflation raises entrenchment risk with each passing month; she did not view 3.5-3.75% as appropriately restrictive in July, and one 25 bp step has not changed the inflation picture (headline CPI accelerated in September, core PCE about 3%). With the labor market
- Rule: lower_50 no, lower_25 no, hold no, raise_25 yes, raise_50 yes (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 90, raise_25 10, raise_50 10
- Rule reasons: lower_50: Easing with inflation well above target and the labor market near maximum employment runs directly against her stance; she opposed even an easing bias in April.; lower_25: Same: she opposes any easing while inflation is above target.; hold: She judges the stance not yet restrictive and says delay raises entrenchment risk 'with each passing month'; as in July, she would dissent in favor of a 25 bp i; raise_25: Her preferred action, in her preferred 25 bp step size.; raise_50: Larger than her preferred step, but it moves in her preferred direction and she has not dissented when the Committee tightens.
- Guidance conditions: Under a raise, she would object (guidance dissent) if the statement signaled that tightening is over or carried an easing bias, as in April. Under a hold, a clear statement commitment to further firming would make her dissent somewhat less certain, but her July record suggests she would still dissent.
- Evidence note: Evidence is current: newest own item is 2026-10-12, five days before the 2026-10-17 communication cutoff. Voting status taken from the previous meeting's roster [fed:roster]. The October speech excerp

### Philip N. Jefferson
- Preferred: hold 0 bp — The September hike was 'an important step' to keep expectations anchored; with longer-term expectations stable and the latest labor data softer, he would prefer to hold for now and gather more data, while keeping a further increase by year end on the table if inflation does not start to cool (the September CPI jump argues against signaling any easing). This matches his pattern of describing the st
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: Easing one meeting after a hike, with inflation too high and risks tilted up, is far from his reading.; lower_25: Same: a cut would undercut the September step he called important for anchoring expectations.; hold: His preferred action: the stance is well positioned to respond to incoming data.; raise_25: Consistent with his conditional reaction function (reconsider the stance if inflation does not cool) and with most participants expecting another hike by year e; raise_50: Larger than his gradual, data-dependent approach warrants with expectations anchored, but he has never dissented and would likely defer if the Chair proposed it
- Guidance conditions: Would accept statement language retaining a tightening bias; would be uncomfortable with wording signaling easing while inflation risks are tilted to the upside.
- Evidence note: Newest own item is 2026-10-01, 16 days before the Fed-communication cutoff, so not stale; it updates the July-based profile (labor-market risks now roughly balanced rather than skewed down). That spee

### Neel Kashkari
- Preferred: raise 25 bp — His stated reaction function is to tighten incrementally while inflation remains elevated, preferring a series of small moves to waiting and later needing bolder action. September CPI shows inflation re-accelerating rather than durably fading, so continuing the small-step path now is his preferred action. The softer September payroll and unemployment readings and cooling wages argue for small step
- Rule: lower_50 no, lower_25 no, hold unclear, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 98, lower_25 95, hold 45, raise_25 4, raise_50 35
- Rule reasons: lower_50: Cutting while inflation is about 3% and rising would contradict his view that tight policy is needed against entrenched inflation.; lower_25: Any cut with inflation elevated and re-accelerating runs against his incremental-tightening reaction function.; hold: He dissented for +25 against a hold in July, but the Committee has since hiked and signaled more; a hold that keeps a December hike in view may be close enough,; raise_25: This is his preferred small, incremental step while inflation remains elevated.; raise_50: He favors a series of small moves over bold ones, and the labor market is softening; he might accept it given the inflation surprise, but it cuts against his st
- Guidance conditions: Under a hold, his vote likely turns on the statement and communication: he would support a hold that leaves further firming clearly on the table, but would lean toward dissent if the statement or guidance implies tightening is over or adds an easing bias (as in his April 2026 guidance dissent, where he treated forward guidance as a policy instrument).
- Evidence note: Thin and stale evidence. His only text evidence is two 2026 dissent statements (May 1 and July 31); other appearances are video-only. His newest item (2026-07-31) is 78 days before the Fed-communicati

### Lorie K. Logan
- Preferred: raise 25 bp — She called September's hike 'an important first step' and estimates the range needs to rise 'an additional 50 basis points or more'; she prefers modest 25 bp steps near term to avoid sharper action later. Inflation data since September give no reason to wait; higher term premiums argue for gradual steps, not a pause.
- Rule: lower_50 no, lower_25 no, hold no, raise_25 yes, raise_50 yes (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 90, raise_25 10, raise_50 10
- Rule reasons: lower_50: Easing with inflation trending above target and policy not restrictive is the opposite of what she wants.; lower_25: Same: she sees the stance as offsides on the easy side.; hold: As in July, she would dissent from leaving policy unchanged when she estimates 50 bp or more of further tightening is needed and inflation re-accelerated.; raise_25: Matches her preferred modest near-term step.; raise_50: Larger than her preferred step but within the 50+ bp she says is needed; she supports moves in her preferred direction.
- Guidance conditions: On a hold, a statement clearly signaling further increases are likely would ease but probably not remove her objection; any language implying the next move could be a cut would draw a guidance dissent (as in April 2026).
- Evidence note: Newest own policy item is 2026-10-01 (15 days before the communication cutoff), so evidence is current; the 2026-10-02 item is non-policy welcome remarks. No SEP at this meeting, so no dots. Expected 

### Anna Paulson
- Preferred: hold 0 bp — The September hike moved policy closer to the restrictiveness she judged was needed. She sees 'some modest further tightening' as possibly warranted only 'if conditions evolve as I expect', and the data since then are mixed: headline CPI jumped, driven by energy, but core inflation is steady, payrolls are soft, unemployment rose to 4.2%, and wage growth is cooling. Because she balances inflation r
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear (likelihoods *derived*)
- Dissent likelihood %: lower_50 90, lower_25 90, hold 10, raise_25 10, raise_50 50
- Rule reasons: lower_50: Cutting right after a hike, with inflation re-accelerating, contradicts her view that cuts need sustained progress on inflation.; lower_25: Same reason: no sustained progress on inflation, and headline CPI rose in September.; hold: This is her preferred action. It lets her assess mixed data after the September hike while keeping further tightening possible.; raise_25: This is consistent with her stated view that some modest further tightening may be warranted. She has no dissents and would back the Committee's center.; raise_50: A 50 bp move goes beyond the 'modest' tightening she has described, given the softening labor market, but she has never dissented.
- Guidance conditions: Her vote does not hinge on the statement's wording for a hold or a 25 bp hike. She would be uncomfortable with language that signals easing or ends the tightening phase, since she sees inflation risks as tilted up and has said returning to 2% is non-negotiable.
- Evidence note: The profile's evidence runs only through May 19, 2026, and marks it stale. The packet adds a newer own item from 2026-09-24, 23 days before the 2026-10-17 communication cutoff, so her evidence is not 

### Jerome H. Powell
- Preferred: hold 0 bp — Inferred, not stated: no Powell item since 2026-05-31. Applying his Chair-era reaction function (weigh both sides of the mandate, move in steps the Committee has signaled), he would likely hold after the September hike. That would let the effect of that hike and of higher long yields be assessed, with soft payrolls and a 4.2 percent unemployment rate weighed against still-elevated inflation. The C
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 unclear
- Dissent likelihood %: lower_50 95, lower_25 85, hold 8, raise_25 10, raise_50 45
- Rule reasons: lower_50: A large cut weeks after a unanimous hike, with inflation near 3 to 3.7 percent, would be far from the data and from the Committee's signal.; lower_25: Reversing the September hike with inflation elevated and risks tilted up would be far from the data; he has never dissented, but this would be outside the Commi; hold: Consistent with 'no urgency' and the data-dependent framing; as a former Chair he would support the Committee's center.; raise_25: The Committee signaled a likely further increase by year end, and he said 'If we need to hike, we will certainly signal that... and we will certainly do it'; he; raise_50: Not signaled and larger than the Committee's step size, which cuts against his signal-first approach, but he has no dissent history and the SEP has four partici
- Guidance conditions: If the Committee holds, he would likely prefer the statement to keep a tightening bias consistent with the September signal of a further increase by year end; inferred, not stated.
- Evidence note: Thin and stale evidence. Powell's newest own item is 2026-05-31, 139 days before the 2026-10-17 communication cutoff. His recent items concern Fed independence, and his 2026 policy remarks were made a

### Christopher J. Waller
- Preferred: raise 25 bp — His September rule was to hold if there was continued progress toward 2 percent and to consider a hike if inflation came in hot. Since September, core PCE has stalled near 3 percent and September CPI ran hot, so the hold condition is not met. With unemployment near its longer-run level and inflation well above target, he has said any serious policy rule calls for raising the rate. He also noted th
- Rule: lower_50 no, lower_25 no, hold yes, raise_25 yes, raise_50 no
- Dissent likelihood %: lower_50 98, lower_25 93, hold 32, raise_25 5, raise_50 65
- Rule reasons: lower_50: Cutting with inflation stalled near 3 percent and the labor market near full employment contradicts his current stated rule; his January dovish case is no longe; lower_25: Same reasoning: no serious policy rule calls for easing when inflation is well above target and unemployment is near its longer-run level.; hold: He prefers a hike but has stated conditional rules rather than dissenting since January; he would accept a hold that keeps a December hike clearly in view.; raise_25: This matches his preference, given that inflation came in hot and there was no continued progress toward 2 percent.; raise_50: He reserves larger, faster hikes for unanchored expectations; longer-term expectations remain stable and job growth is soft, so 50 bp goes too far.
- Guidance conditions: His yes on a hold depends on the statement and communications keeping a further increase clearly in prospect (a tightening bias). A hold that signaled a pause or a return to neutral guidance would make a hawkish dissent much more likely.
- Evidence note: Evidence is current: his newest item (2026-10-08) is 9 days before the 2026-10-17 communication cutoff. That speech is about SEP signaling and does not state his preference for October, so his October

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

# Economic briefing — snapshot `2026-10-28`

Meeting 2026-10-27 to 2026-10-28; SEP meeting: no. Fed-communication cutoff 2026-10-17; data cutoff 2026-10-27. Built mechanically (D25); quotes are verbatim with item ids.

## Roster [fed:roster]
Voters: Kevin Warsh, John C. Williams, Michael S. Barr, Michelle W. Bowman, Lisa D. Cook, Beth M. Hammack, Philip N. Jefferson, Neel Kashkari, Lorie K. Logan, Anna Paulson, Jerome H. Powell, Christopher J. Waller. Chair: Kevin Warsh; Vice Chair: John C. Williams.
Note: Roster is the previous meeting's voters; check for Board changes or alternates since then.

## Previous statement [fed:statement-2026-09-16]

The Federal Open Market Committee approved the following statement for release by a 12 – 0 vote:

The Committee decided to raise the target range for the federal funds rate by 1/4 percentage point to 3-3/4 to 4 percent, in support of the Federal Reserve's dual mandate. The Committee is continuing its policy of maintaining ample reserves in the banking system.

Economic activity is expanding at a solid pace. While uncertainty remains elevated owing, in part, to geopolitical developments, domestic spending has been resilient. Productivity growth is strong, and capital investment is robust. Job gains have kept pace with the workforce, and the unemployment rate has changed little.

Inflation remains elevated. Today's policy action will support a timelier return to the Committee's 2 percent goal. The Committee will deliver price stability.

## Decisions and votes, last 12 months

| Meeting | Target range | Change | Vote | Dissents (type, lean, preferred) | Source |
| --- | --- | --- | --- | --- | --- |
| 2025-10-29 | 3.75–4.0 | -25 bp | 10–2 | Stephen I. Miran (rate, dovish, -50 bp); Jeffrey R. Schmid (rate, hawkish, +0 bp) | [fed:vote-record-2025-10-29] |
| 2025-12-10 | 3.5–3.75 | -25 bp | 9–3 | Stephen I. Miran (rate, dovish, -50 bp); Austan D. Goolsbee (rate, hawkish, +0 bp); Jeffrey R. Schmid (rate, hawkish, +0 bp) | [fed:vote-record-2025-12-10] |
| 2026-01-28 | 3.5–3.75 | +0 bp | 10–2 | Stephen I. Miran (rate, dovish, -25 bp); Christopher J. Waller (rate, dovish, -25 bp) | [fed:vote-record-2026-01-28] |
| 2026-03-18 | 3.5–3.75 | +0 bp | 11–1 | Stephen I. Miran (rate, dovish, -25 bp) | [fed:vote-record-2026-03-18] |
| 2026-04-29 | 3.5–3.75 | +0 bp | 8–4 | Stephen I. Miran (rate, dovish, -25 bp); Beth M. Hammack (guidance, hawkish, +0 bp); Neel Kashkari (guidance, hawkish, +0 bp); Lorie K. Logan (guidance, hawkish, +0 bp) | [fed:vote-record-2026-04-29] |
| 2026-06-17 | 3.5–3.75 | +0 bp | 12–0 | none | [fed:vote-record-2026-06-17] |
| 2026-07-29 | 3.5–3.75 | +0 bp | 9–3 | Beth M. Hammack (rate, hawkish, +25 bp); Neel Kashkari (rate, hawkish, +25 bp); Lorie K. Logan (rate, hawkish, +25 bp) | [fed:vote-record-2026-07-29] |
| 2026-09-16 | 3.75–4.0 | +25 bp | 12–0 | none | [fed:vote-record-2026-09-16] |

## Market expectations for this meeting (always included)

- "The market-implied policy path, Treasury yields, near-term inflation compensation, and equity prices all increased, and the dollar depreciated." [fed:minutes-2026-09-16]
- "Regarding expectations for U.S. monetary policy, the manager noted that the market-implied path for monetary policy had risen notably over the intermeeting period and that both market prices and market outreach indicated that investors placed high odds on a 25 basis point increase in the target range for the federal funds rate at the September meeting." [fed:minutes-2026-09-16]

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

- **Average hourly earnings** [econ:CES0500000003], as of 2026-10-26 (vintage 2026-10-02): 2026-04 37.41, 2026-05 37.49, 2026-06 37.59, 2026-07 37.64, 2026-08 37.76, 2026-09 37.81. Percent change from 12 months earlier: 2026-04 3.57, 2026-05 3.34, 2026-06 3.38, 2026-07 3.21, 2026-08 3.11, 2026-09 3.02
- **CPI inflation** [econ:CPIAUCSL], as of 2026-10-26 (vintage 2026-10-14): 2026-04 332.407, 2026-05 333.979, 2026-06 332.568, 2026-07 332.813, 2026-08 334.131, 2026-09 336.298. Percent change from 12 months earlier: 2026-04 3.78, 2026-05 4.17, 2026-06 3.46, 2026-07 3.3, 2026-08 3.35, 2026-09 3.72
- **Core CPI inflation** [econ:CPILFESL], as of 2026-10-26 (vintage 2026-10-14): 2026-04 335.423, 2026-05 336.121, 2026-06 336.065, 2026-07 336.789, 2026-08 337.765, 2026-09 338.896. Percent change from 12 months earlier: 2026-04 2.74, 2026-05 2.82, 2026-06 2.57, 2026-07 2.47, 2026-08 2.45, 2026-09 2.57
- **10-year Treasury yield** [econ:DGS10], as of 2026-10-26 (vintage 2026-10-26): 2026-10 5.09, 2026-10 5.15, 2026-10 5.12, 2026-10 5.13, 2026-10 4.96, 2026-10 5
- **Real GDP** [econ:GDPC1], as of 2026-10-26 (vintage 2026-09-30): 2025-01 23650.213, 2025-04 23884.563, 2025-07 24112.966, 2025-10 24125.479, 2026-01 24274.383, 2026-04 24408.011. Quarter-over-quarter growth at an annual rate (percent): 2025-01 0.14, 2025-04 4.02, 2025-07 3.88, 2025-10 0.21, 2026-01 2.49, 2026-04 2.22
- **Nonfarm payrolls** [econ:PAYEMS], as of 2026-10-26 (vintage 2026-10-02): 2026-04 158798, 2026-05 158861, 2026-06 158892, 2026-07 158882, 2026-08 159015, 2026-09 159044. Change from the previous month (thousands): 2026-04 148.0, 2026-05 63.0, 2026-06 31.0, 2026-07 -10.0, 2026-08 133.0, 2026-09 29.0
- **PCE inflation** [econ:PCEPI], as of 2026-10-26 (vintage 2026-09-30): 2026-03 130.105, 2026-04 130.672, 2026-05 131.241, 2026-06 131.106, 2026-07 131.172, 2026-08 131.579. Percent change from 12 months earlier: 2026-03 3.37, 2026-04 3.57, 2026-05 3.82, 2026-06 3.45, 2026-07 3.36, 2026-08 3.42
- **Core PCE inflation** [econ:PCEPILFE], as of 2026-10-26 (vintage 2026-09-30): 2026-03 129.03, 2026-04 129.395, 2026-05 129.796, 2026-06 129.969, 2026-07 130.133, 2026-08 130.455. Percent change from 12 months earlier: 2026-03 3.11, 2026-04 3.08, 2026-05 3.16, 2026-06 3.04, 2026-07 2.98, 2026-08 3.01
- **Unemployment rate** [econ:UNRATE], as of 2026-10-26 (vintage 2026-10-02): 2026-04 4.3, 2026-05 4.3, 2026-06 4.2, 2026-07 4.1, 2026-08 4.1, 2026-09 4.2

## Minutes of the previous meeting [fed:minutes-2026-09-16]

### Policy discussion (always included in full)
- "In their consideration of monetary policy at this meeting, all participants supported raising the target range for the federal funds rate 1/4 percentage point to 3-3/4 to 4 percent." [fed:minutes-2026-09-16]
- "Participants generally emphasized that inflation remained elevated while the labor market appeared to be near full employment, with some signs of strengthening, and that economic activity was expanding at a solid pace." [fed:minutes-2026-09-16]
- "Furthermore, almost all participants assessed that, while inflation risks were tilted to the upside, risks to the labor market had diminished and were now broadly balanced." [fed:minutes-2026-09-16]
- "Based on the outlook and the changing balance of risks, all participants viewed a higher target range for the federal funds rate as appropriate." [fed:minutes-2026-09-16]
- "Participants judged that this would support a timelier return of inflation to the Committee's 2 percent goal." [fed:minutes-2026-09-16]
- "Many participants emphasized that a higher path for the target range would be prudent on risk-management grounds, providing insurance against inflation remaining persistently above target due to stronger-than-expected demand or further adverse supply shocks." [fed:minutes-2026-09-16]
- "A number of participants viewed a higher path for the target range as necessary based on their modal outlooks rather than on risk-management grounds." [fed:minutes-2026-09-16]
- "Some participants remarked that a higher policy rate would diminish the risk of persistently elevated inflation unanchoring inflation expectations and becoming further entrenched." [fed:minutes-2026-09-16]
- "A couple of participants emphasized that a higher policy rate would help prevent sector-specific price increases stemming from energy market disruptions and AI-related demand from broadening out and generating more persistent inflation dynamics." [fed:minutes-2026-09-16]
- "A couple of participants remarked on having increased their estimate of the neutral federal funds rate and thus their view of the appropriate setting of the target range for the federal funds rate." [fed:minutes-2026-09-16]
- "Several participants stated that they viewed the current policy rate as not restrictive or only mildly restrictive." [fed:minutes-2026-09-16]
- "With regard to the outlook for monetary policy beyond the current meeting, most participants assessed that another increase in the target range for the federal funds rate would likely be appropriate by year end." [fed:minutes-2026-09-16]
- "Participants emphasized, however, that they approached each meeting with an open mind and decisions at future meetings would depend on incoming information and its implications for the outlook and the balance of risks." [fed:minutes-2026-09-16]
- "Regarding balance sheet policy, a few participants observed that Treasury markets had been functioning smoothly but noted the importance of planning for market stress." [fed:minutes-2026-09-16]
- "They suggested strengthening the Federal Reserve's strategy, communications, and tools for addressing market dysfunction, should it occur, while limiting the Federal Reserve's footprint in the Treasury market." [fed:minutes-2026-09-16]

### Other policy-relevant sentences
- "Regarding expectations for U.S. monetary policy, the manager noted that the market-implied path for monetary policy had risen notably over the intermeeting period and that both market prices and market outreach indicated that investors placed high odds on a 25 basis point increase in the target range for the federal funds rate at the September meeting." [fed:minutes-2026-09-16]
- "Both market- and survey-based measures of longer-term inflation expectations remained stable at levels consistent with the Committee's 2 percent longer-run inflation objective." [fed:minutes-2026-09-16]
- "When reviewing money markets, the manager observed that conditions had remained stable over the intermeeting period, with the effective federal funds rate (EFFR) steady relative to the interest on reserve balances (IORB) rate and with repurchase agreement (repo) rates trading just below that level on average." [fed:minutes-2026-09-16]
- "The unemployment rate moved down to 4.1 percent in July and August, 0.3 percentage point lower than its average in the second half of last year." [fed:minutes-2026-09-16]
- "With elevated inflation and economic growth proving more resilient than expected, most foreign central banks remained focused on inflation risks." [fed:minutes-2026-09-16]
- "The European Central Bank raised its policy rate, citing continued inflationary pressures from the Middle East conflict." [fed:minutes-2026-09-16]
- "Staff Review of the Financial Situation Over the intermeeting period, both the market-implied expected path of the federal funds rate and nominal Treasury yields increased notably, driven largely by news about geopolitical developments and FOMC-related communications amid a still-resilient economic outlook." [fed:minutes-2026-09-16]
- "Despite increasing across all maturities, inflation compensation remained consistent with expectations that PCE inflation will return to 2 percent." [fed:minutes-2026-09-16]
- "Market-based expectations for monetary policy rates in major advanced foreign economies (AFEs) moved up notably as global energy prices increased." [fed:minutes-2026-09-16]
- "In secured markets, the Tri-Party General Collateral Rate averaged 3 basis points below the IORB rate, as markets absorbed sizable net Treasury bill issuance over the period without significant pressure on secured rates." [fed:minutes-2026-09-16]
- "Staff Economic Outlook Total inflation was expected to decline over the remainder of the year, as retail gasoline prices were projected to move lower and core inflation was forecast to edge down." [fed:minutes-2026-09-16]
- "The unemployment rate was expected to remain below the staff's estimate of the longer-run rate through 2029." [fed:minutes-2026-09-16]
- "Risks to the inflation forecast were seen as skewed to the upside, given the possibility that inflation could prove to be more persistent than the staff anticipated." [fed:minutes-2026-09-16]
- "Participants' Views on Current Conditions and the Economic Outlook In conjunction with this FOMC meeting, 18 participants submitted projections of the most likely outcomes for real GDP growth, the unemployment rate, and inflation." [fed:minutes-2026-09-16]
- "The projections were based on participants' individual assessments of appropriate monetary policy, including their projections of the federal funds rate." [fed:minutes-2026-09-16]
- "Participants noted that inflation remained elevated and that they had not seen sufficient progress on lowering inflation in recent months." [fed:minutes-2026-09-16]
- "A few participants noted that certain items in the PCE price index—software and portfolio management fees in particular—had made relatively large contributions to recent PCE inflation readings, and that those contributions would likely be reduced somewhat with the upcoming changes to the BEA's methodology." [fed:minutes-2026-09-16]
- "A few participants observed that the 3-month change measure of core PCE inflation showed a material decline since the start of the year but cautioned that this measure is more volatile than the 12-month change measure and has shown a strong tendency to understate inflation in the second half of the year compared with the first half." [fed:minutes-2026-09-16]
- "Participants generally expected that inflation would remain elevated in the near term and then decline toward 2 percent over the medium term under appropriate monetary policy." [fed:minutes-2026-09-16]
- "Participants generally assessed inflation risk as skewed to the upside; some participants remarked that those risks had become more skewed to the upside in recent months." [fed:minutes-2026-09-16]
- "Several participants noted that the possibility of further tariff increases was also an upside risk to inflation." [fed:minutes-2026-09-16]
- "Some participants expressed concerns that, after more than five years of inflation above 2 percent, elevated inflation rates could begin to affect inflation expectations and wage- and price-setting decisions." [fed:minutes-2026-09-16]
- "Several participants noted that dynamism in the labor market was unusually low, as reflected by low rates of hiring and layoffs, a low job-finding rate, and a persistently elevated long-term unemployment rate." [fed:minutes-2026-09-16]

## The Chair's recent communications (Kevin Warsh)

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

## Each voter's latest policy signal

- **Kevin Warsh** (2026-08-28): "Innovation is the conference theme, and I believe that the public and the markets—in their collective wisdom—understand that innovations in the conduct of policy at the Fed will help deliver price stability alongside full employment." [speech:warsh:2026-08-28:warsh20260828a-htm] "But in tracking underlying inflation, wage growth has not proven a reliable indicator of future inflation for a very long time.18 To try to gauge underlying inflation, I find it instructive to disaggregate the 199 individual components of the PCE price measure." [speech:warsh:2026-08-28:warsh20260828a-htm] "Especially in light of recent developments, it is a credit to the Fed as an institution—and consistent with the best of the Fed's traditions—that market prices show confidence that we will deliver price stability." [speech:warsh:2026-08-28:warsh20260828a-htm]
- **John C. Williams** (2026-09-29): "Given that context—and to support a timelier return to 2 percent inflation—the FOMC recently raised the target range for the federal funds rate by 1/4 of a percentage point to 3-3/4 to 4 percent.7 While monetary policy cannot move ships or reopen pipelines and refineries, it can diminish the risk that these supply shocks spill over into broader and more persistent inflation." [speech:williams:2026-09-29:wil260929] "With the policy action we took at our September meeting, there is no need for urgency, and we have time to gather more information." [speech:williams:2026-09-29:wil260929] "If the economy evolves in a manner broadly consistent with my forecast, one further upward adjustment of the federal funds target range may be appropriate late this year to support a timelier return of inflation to target." [speech:williams:2026-09-29:wil260929] "But that is just my forecast, and time—and the totality of the data—will tell." [speech:williams:2026-09-29:wil260929]
- **Michael S. Barr** (2026-09-29): "Significant monetary policy tightening by the FOMC, along with an easing of supply constraints, helped lower inflation, and by early 2025 it was running close to our objective." [speech:barr:2026-09-29:barr20260929a-htm] "Implications of AI for Monetary Policy In terms of monetary policymaking, as I have noted in a previous speech, monetary policy is not well suited to dealing with structural changes in the economy, and it could be difficult for policymakers to assess in real time whether changes to the labor market are structural or cyclical.5 In the event that we see a long-lasting boost to productivity growth, wages and economic activity could grow more than would otherwise be the case without putting upward pressure on inflation, as I mentioned." [speech:barr:2026-09-29:barr20260929a-htm] "Risks to achieving our inflation target have increased, while risks to the labor market have receded, so we need to recalibrate policy to get us in a better position that more evenly balances risks to both components of our dual mandate." [speech:barr:2026-09-29:barr20260929a-htm]
- **Michelle W. Bowman** (2026-10-14): "Frontline examiners, risk and surveillance specialists, and Reserve Bank and Board staff knew about SVB's exposure to interest rate and liquidity risk at least as early as nine full months before the Federal Deposit Insurance Corporation took the bank into receivership." [speech:bowman:2026-10-14:bowman20261014a-htm] "But where supervisors perpetually delay communication or action—to continually wait for additional evidence, more concurrence, or another committee meeting—supervision bogs down and loses effectiveness." [speech:bowman:2026-10-14:bowman20261014a-htm]
- **Lisa D. Cook** (2026-09-30): "As you can see in Figure 1, the unemployment rate in rural communities has generally been quite close to the national unemployment rate, with the exception of the pandemic period when it rose less and recovered more quickly." [speech:cook:2026-09-30:cook20260930a-htm]
- **Beth M. Hammack** (2026-10-12): "Based on current conditions, forecasts, and risks to the inflation side of our mandate, I believe a restrictive policy stance will be needed for us to reach our destination in a timely fashion." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun] "The Center also produces alternative inflation measures—median CPI, trimmed-mean CPI, and median PCE inflation among them—in an attempt to remove some of the volatility from inflation measures and extract the medium-term inflation trend." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun] "They are likely to be more persistent and usually require a more restrictive policy to reign them in." [speech:hammack:2026-10-12:sp-20261012-trimming-the-sails-communicating-my-reaction-fun]
- **Philip N. Jefferson** (2026-10-01): "While I view the risks to both economic activity and employment as roughly balanced at this point, I see upside risks to inflation." [speech:jefferson:2026-10-01:jefferson20261001a-htm] "Then, I will discuss the FOMC's policy decision last month and offer a few thoughts on how I will assess the appropriate future path of monetary policy." [speech:jefferson:2026-10-01:jefferson20261001a-htm] "Monetary Policy Considering the economic conditions that persisted through mid-September, the FOMC voted last month to raise the target range for the federal funds rate by a 1/4 percentage point to 3-3/4 to 4 percent as shown in figure 8." [speech:jefferson:2026-10-01:jefferson20261001a-htm]
- **Neel Kashkari** (2026-07-31): "I dissented against the FOMC’s policy action this week because I preferred to raise the target range for the federal funds rate by 0.25 percentage point." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "The economy today is in a much, much better place than it was then: Unemployment is lower and inflation is much lower." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "But to manage against the risk that high inflation could become entrenched, I would rather tighten policy incrementally as we gather more data on the path of inflation and employment." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "If inflation remains elevated, in my view, a potential series of small policy moves would be better than waiting and eventually concluding that even bolder actions were necessary." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent] "On the other hand, if inflation durably fades, a strategy of small policy steps would allow the FOMC to slow or pause subsequent adjustments without unnecessary impact on the real economy." [speech:kashkari:2026-07-31:statement-on-my-fomc-dissent]
- **Lorie K. Logan** (2026-10-02): "This includes how both the postpandemic migration boom and the subsequent immigration restrictions influenced price stability and labor market dynamics directly relating to our monetary policy responsibilities." [speech:logan:2026-10-02:lkl261002]
- **Anna Paulson** (2026-09-24): "Coming into the summer, I was asking myself whether policy was restrictive enough to deliver 2 percent inflation — or whether a somewhat higher federal funds rate might be needed." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech] "That's why I supported raising the federal funds rate by 25 basis points at last week's meeting." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech] "Looking ahead, if conditions evolve as I expect, some modest further tightening may be warranted." [speech:paulson:2026-09-24:260924-10th-annual-fintech-conference-speech]
- **Jerome H. Powell** (2026-05-31): 
- **Christopher J. Waller** (2026-10-08): "As you know, in September the Federal Open Market Committee (FOMC) voted to raise our policy rate 25 basis points to 3.75 percent to 4 percent after nine months during which we held it steady." [speech:waller:2026-10-08:waller20261008a-htm] "Suppose that a majority of FOMC voters decide that policy needs to be more restrictive and that it is fairly clear to the public that some tightening is likely." [speech:waller:2026-10-08:waller20261008a-htm] "Between the SEP and policymakers' outlook speeches that encompass their interpretation of additional economic data, markets have interpreted that the Committee is likely to raise the policy rate 50 basis points in the coming months." [speech:waller:2026-10-08:waller20261008a-htm]

Simulation inputs — quotes are public statements; the simulation's own text is not.
