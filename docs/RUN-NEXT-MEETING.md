# Run the next meeting

*Moved here from the README on 2026-12-10 (#30) to keep the README short; the steps are unchanged.*

These are the same 14 steps, with the same numbers, that `python3 scripts/next_meeting.py status <decision day>`
checks off and the `next-meeting` skill walks through. `<snapshot>` is the decision day, e.g. `2027-01-27`.

1. **Register the meeting.** Check the dates and whether it has a dot plot (marked * on the
   [Fed calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)), then
   `python3 scripts/snapshot.py add-meeting --start YYYY-MM-DD --end YYYY-MM-DD [--sep]`
   (add `--variant early --data-cutoff blackout` for an early run). `python3 scripts/snapshot.py cutoffs` shows its cutoffs.
2. **Create the snapshot folder:** `python3 scripts/snapshot.py init <snapshot>`
3. **Collect Fed records:** `python3 scripts/collect_fed_records.py <snapshot>`: previous statement, implementation
   note, minutes, latest dot plot, 12 months of votes, the roster. It then checks the snapshot; skim
   `tests/verification-report.md` for anything FAILED or marked NEEDS YOU. If the last minutes weren't out yet,
   rerun with `--refresh` once they are.
4. **Collect speeches and testimony** after the blackout starts: `python3 scripts/collect_speeches.py <snapshot> --refresh`,
   up to 10 items per voter from the 6 months before, plus dissent statements. A new Reserve Bank president needs an
   entry in `data/member-sources.json`. For any "topic unclear" item in the verification report, set its `call` in
   `data/topic-calls.json` and rerun. Needs a Mac (press-conference PDFs are read with `scripts/tools/pdf_text.swift`).
5. **Every voter has a member profile.** `status` lists any voter in the snapshot's roster with no profile or no
   supported speech source, and warns in January, when the rotating seats change. Follow
   [docs/NEW-MEMBER.md](NEW-MEMBER.md) to add one (profile, speech source, `first_meeting`, then
   `python3 scripts/build_member_skills.py`). For a returning member whose views shifted, edit `profiles/<member>.md`
   and bump its `profile_version`.
6. **Collect economic data** on or after the day before the meeting: `python3 scripts/collect_econ_data.py <snapshot>`.
   Needs your FRED key in `.env` (see [data/README.md](../data/README.md)); if run earlier, it is marked provisional.
7. **Build the evidence digests** (the short packets the members read): `python3 scripts/build_digests.py <snapshot>`.
8. **Record the market's odds** by hand in `data/market-pricing.csv`: one row per outcome (meeting, as-of date,
   outcome, probability in percent, source type `WIRP` or `news_article`, source, source date, URL), from a dated
   source the day before the decision. Probabilities only, no screenshots. Check: `python3 scripts/market_pricing.py validate`.
9. **Check and freeze the snapshot:** `python3 scripts/snapshot.py validate <snapshot>`, then
   `python3 scripts/snapshot.py freeze <snapshot>`. After this its inputs can't change.
10. **Run the committee** the agreed number of times, following `.claude/skills/meeting-runner/SKILL.md`:
    `scripts/runner.py prepare` → one call per member → `runner.py chair` (computed) → `runner.py second` (only for
    members whose vote is unclear) → `runner.py decision` → statement call →
    `runner.py assemble … --model=<model id>` (records which AI model played the members). Every official prediction also
    gets the **plain-model baseline** (D50): the same model and inputs with no committee, one call
    (`scripts/plain_baseline.py`; see the meeting-runner skill). The committee adds something only where it beats it.
11. **Combine repeated runs into the official prediction:**
    `python3 scripts/pool_runs.py <snapshot> results/<snapshot>/run-1/chair/runs.json results/<snapshot>/run-2/chair/runs.json … --md results/<snapshot>/pooled-d35.md --json results/<snapshot>/pooled-d35.json`
12. **Commit and push before 2 p.m. ET on decision day** (run `git status` first; `.env` must not appear). Then
    `python3 scripts/next_meeting.py lock-results` adds the new run outputs to `tests/results-lock.json`; commit that too.
13. **Score against what happened** (including `python3 scripts/plain_baseline.py score <snapshot> --md …`), once a later snapshot holds the meeting's vote record and statement (in
    practice: register the following meeting and run step 3 for it; `status` names the snapshot once it exists):
    `python3 scripts/score_committee.py <snapshot> results/<snapshot>/run-<n> --md results/<snapshot>/run-<n>/score.md`
    for each run, then rerun step 11. The scorer's own check: `python3 scripts/score_committee.py self-check <snapshot>`.
    Headline meetings also get `python3 scripts/december_report.py <decision day> --md <out.md>`. For a meeting re-run
    after the fact, run the memorization probe: `python3 scripts/memorization_probe.py prompt|score|summary …` (see its
    `--help`).
14. **Rebuild the page data and the results index:** `python3 scripts/build_artifact_data.py` regenerates `artifact/data.js` from `results/`;
    after the runs are committed, `python3 scripts/results_index.py` updates `results/INDEX.md` (each run's inputs, commit and raw output).
    Preview with `python3 -m http.server 8765 --directory artifact` and open http://localhost:8765. Publishing needs the
    owner's OK.
