# Member skill template (issue #5)

Every member skill lives at `.claude/skills/member-<surname>/SKILL.md` and has three parts. Copy
this file's structure; only the **Profile** differs between members. The "How to run" and "Output"
sections are identical in every member skill so runs are comparable.

## 1. Frontmatter

```yaml
---
name: member-<surname>
description: Shadow FOMC member skill for <Full Name> (<role>). Use inside a Shadow FOMC run to give this participant's economy view, policy preference, vote, dissent, and dots from a snapshot folder. Simulation only.
---
```

## 2. Profile (reasoning, not dated evidence — SPEC D1)

- `profile_version`: date written or last revised (bump on any change, D14)
- `evidence_through`: the latest source the profile itself draws on. **Must be before the earliest
  cutoff of any snapshot the skill is tested on**, so a backtest can't learn its own answer
  (for the 2026 backtests: before 2026-09-05).
- `evidence_status`: `normal` or `thin` (from `data/member-notes.json`, D22)
- Role and voting status (voting status always comes from the snapshot's roster at run time)
- How they reason: what they weigh, their reaction function, their dissent pattern. **Every
  point cites its source** (snapshot item id and URL).
- Known limitations of the profile (e.g. shifted views, thin evidence)

Dated quotes and current data are **not** stored in the profile; the skill reads them from the
snapshot at run time.

## 3. How to run and Output

Identical text in every member skill; see `.claude/skills/member-hammack/SKILL.md` for the
current version. Outputs are checked by `scripts/check_member_output.py`.
