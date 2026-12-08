# Adding a new voting member

Each committee member in a run is played by its own **member skill**
(`.claude/skills/member-<surname>/SKILL.md`). A skill is built from a **profile** you write by hand
(`profiles/<surname>.md`). New skills are never written by the model during a run: if a voter has no
profile, the run can't start.

You need this page when:

- **Every January.** Four of the twelve voting seats rotate among the Reserve Bank presidents. New York
  always votes; the other four seats move to new banks.
- **When someone joins or leaves.** A new Governor, a new Chair, or a new Reserve Bank president.

`python3 scripts/next_meeting.py status <meeting>` tells you when this is needed. Step 5 ("Every voter has
a member profile") lists voters with no profile or no speech source. It also warns when a January roster
was copied from the previous year's minutes.

## Steps

### 1. Confirm who votes

Check the Fed's list of current members and voters at
https://www.federalreserve.gov/monetarypolicy/fomc.htm.

The roster in a snapshot is copied from the most recent minutes released before the meeting. In January,
those minutes are from December, so they show **last year's** rotating voters. Compare them with the Fed
page.

**Open problem (needs an owner decision before January 2027):** there is not yet a supported way to
correct a snapshot's roster by hand. Open an issue proposing one, for example a dated, sourced override
file read by `collect_fed_records.py`. Get it approved before the January blackout. Do not hand-edit
`roster.json` in a snapshot.

### 2. Tell the speech collector where the new member speaks

- **Governors** are found by name in the Board's speech and testimony feeds. They need no entry.
- **Reserve Bank presidents** need an entry in `data/member-sources.json` under `"presidents"`, using
  their full name exactly as it appears in the minutes.
- **If the bank already has a collector** (`ny`, `cle`, `mpls`, `dal`, `phl`), copy a neighboring entry's
  fields.
- **If it doesn't** (Chicago, Richmond, San Francisco, Atlanta, Boston, Kansas City and St. Louis don't
  yet):
  1. Write a function `<code>_entries(member, cfg, refresh)` in `scripts/collect_speeches.py`.
  2. Model it on `ny_entries` or `dal_entries`. It returns `entry(...)` items with a title, URL,
     publication date and kind.
  3. Add it to `ADAPTERS`.
  4. Add a test in `tests/test_speeches.py` that uses a saved copy of the bank's listing page
     (`tests/fixtures/`).
  5. Open an issue first, as with any change to how data is collected.

Then run `python3 scripts/next_meeting.py check-sources` to confirm the new bank's page responds.

### 3. Write the profile

Copy the structure of `docs/member-skill-template.md` (an existing profile such as `profiles/logan.md`
is a good model). Name the file after the surname in lowercase, e.g. `profiles/goolsbee.md`.

The rules that keep the project honest:

- **Cite every claim about how they reason**, using a source dated before the meeting.
- **Set `evidence_through`** to your latest source. It must be **before the cutoff of the first meeting
  the profile is used in**, so the profile can't contain the answer.
- **Add a `first_meeting` line** naming that meeting's snapshot:

  ```
  - `first_meeting`: 2027-01-27
  ```

  The build script checks this profile against that meeting. Without the line, it would check against
  the earliest meeting in the project (September 2026), before the new member's sources existed.
- **Set `evidence_status`** to `thin` in `data/member-notes.json` if they've said little in public.
- **Leave out current quotes and data.** The skill reads those from the snapshot at run time.
- **Never edit an existing profile in place** for a past meeting. Bump `profile_version`; past runs
  record which version they used.

### 4. Build and check the skill

```bash
python3 scripts/build_member_skills.py --check-only
```

This checks every profile's quotes against its cited sources and its dates against its first meeting.
Fix anything it reports, then build:

```bash
python3 scripts/build_member_skills.py
```

### 5. Confirm and commit

```bash
python3 scripts/next_meeting.py status <meeting>
```

Step 5 should now show `[x]`. Run the tests (`python3 -m unittest discover -s tests`) and check that
`git status` does not list `.env`. Then commit the profile, the generated skill, the member-sources
entry and any new collector together.

## Members who leave

Keep their profile and skill. Past runs and the website refer to them. A run only uses voters in the
snapshot's roster, so an unused profile does nothing.
