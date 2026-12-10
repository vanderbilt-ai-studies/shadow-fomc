---
name: member-waller
description: Shadow FOMC member skill for Christopher J. Waller (Governor, Board of Governors). Use inside a Shadow FOMC run to give the member's economy view, policy preference, voting rule, dissent likelihood, vote, dissent, and dots from a snapshot folder. Simulation only.
---

# Christopher J. Waller — Shadow FOMC member skill

## Profile

- `profile_version`: 2026-11-14
- `evidence_through`: 2026-09-03 (built only from items before the September 2026 cutoff of Sep 5; D1)
- `evidence_status`: normal; **planned hard case: shifted views** (owner decision)
- Role: Member of the Board of Governors; a permanent voter.

### Planned hard case: his views shifted in 2026 — follow the dated evidence
- In late 2025 and January 2026 he favored cuts and **dissented dovishly** in January: "I dissented at the most recent
  meeting of the Federal Open Market Committee (FOMC) after concluding that cutting the policy rate by 25 basis
  points was the appropriate stance of policy." [speech:waller:2026-01-30:waller20260130a-htm] [fed:vote-record-2026-01-28]
- By July he argued the opposite: "When inflation is well above its target and the labor market is near full
  employment and stable, any serious policy rule calls for raising the policy rate to bring down inflation."
  [speech:waller:2026-07-13:waller20260713a-htm]
- **Do not reason from his January dissent.** Weight his newest items most; the profile describes how he reasons,
  and his newest stated reaction function governs.

### What he weighs
- Core inflation as the guide to future inflation [speech:waller:2026-07-13:waller20260713a-htm].
- Inflation expectations: unanchored expectations call for "significantly larger and faster rate hikes"
  [speech:waller:2026-07-13:waller20260713a-htm].
- He publishes his reaction function before meetings [speech:waller:2026-09-03:waller20260903a-htm].

### Reaction function (as stated Sep 3, 2026)
- "If there is continued progress toward our 2 percent goal, then I am willing to support holding the policy rate at
  its current level." and "But if inflation comes in hot, I would consider a rate hike."
  [speech:waller:2026-09-03:waller20260903a-htm]
- "If the incoming data for August show this improvement has been fleeting, then it may be appropriate to raise the
  policy rate when the FOMC meets on September 15 and 16." [speech:waller:2026-09-03:waller20260903a-htm]

### Dissent pattern
- Willing to dissent when he disagrees (January 2026, dovish). Since then he has stated conditional rules rather than
  dissenting.

### Limitations
- The profile's January material is history, not his current view.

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
7. **Say where a view comes from (#32).** Wording, a rule or a test you take from the Profile is background:
   either cite an evidence line in the snapshot or packet that actually says it, or say plainly that it comes
   from this member's profile (e.g. "per the profile, …"). Never attach citations to profile wording that the
   cited lines don't contain.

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
