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
