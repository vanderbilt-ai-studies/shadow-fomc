# Shadow FOMC — guidance for the development agent

A multi-agent simulation of the FOMC built as Claude skills. **[SPEC.md](SPEC.md) is the source
of truth** for scope, cutoffs, outputs, scoring, and acceptance criteria (AC1–AC10). Read the
section an issue links to; don't load every snapshot or source into context.

## Work one issue at a time

- Read this file, the issue, and the SPEC sections it cites. Do only the issue's included work.
- Loop toward the issue's acceptance criteria: implement, run the actual checks, inspect the
  output, revise, retest.
- **Stop and report** when the checks pass, when a decision isn't in SPEC.md §9, or when access
  fails (a site blocks requests, an API needs a key).
- **Two-attempt limit:** after 2 failed attempts at the same check, stop and report what you
  tried and what you observed. Don't keep retrying.
- **Ask before any run that goes through the full committee more than once** (repeat runs,
  backtest batches, December runs). One full-committee run for an issue's check is fine.
- Report changed files, the commands you ran, actual results, and anything unresolved.
  Never report a check as passing that you didn't run.
- Commit reviewed work with the issue number (`Refs #N`, or `Closes #N` when all criteria are met).

## Reusability — every issue follows this (SPEC §3, D14)

- **Nothing is tied to one meeting.** Every script and skill takes the snapshot name as input.
  Meeting dates live only in `data/meetings.json` (added with `snapshot.py add-meeting`); a test
  fails if a script contains a hardcoded date. Tests may use real meetings as examples.
- **Look up the roster per meeting** from the snapshot; never hardcode who votes.
- **Version member profiles:** `profile_version` and `evidence_through` dates in each profile;
  bump `profile_version` on any change. Runs record the versions they used.
- **Update `docs/RUN-NEXT-MEETING.md`** (the run steps, moved from the README) with the exact command for any step
  your issue adds or changes.

## Verification — every collector (SPEC D17)

- **Every collector ends by calling `verify_snapshot.main([])`**, which re-checks all snapshots and
  rewrites `tests/verification-report.md`. The owner skims that report instead of checking by hand.
- **A new data source adds its own checks** as `scripts/checks/<source>.py` exposing `CHECKS`
  (see `checks/fed_records.py`). Each check must re-derive its answer independently — a different
  source, page section, or extraction method — not re-read the collector's own output.
- **Check the checks:** for each new check, add a test that breaks a copy of a real snapshot and
  confirms the check FAILS (see `tests/test_verify.py`).
- Report what automation can't settle as NEEDS YOU; never guess (e.g. unclear dissent leans).
- Collection decisions (what was kept, excluded, and why) are logged in `data/collection-logs/`;
  the owner's topic calls live in `data/topic-calls.json` (D20).
- The owner still approves issues, decisions, and freezes.

## Rules that protect the results

- **Cutoffs are the whole point.** Nothing published after a snapshot's cutoff may enter it
  (SPEC §4). Record every item's source URL and publication date/time in the manifest.
- **Frozen snapshots and committed December outputs are never edited.** If something is wrong,
  report it; don't fix it in place.
- **Member skills hold reasoning, not dated evidence.** Quotes and speeches come from the
  snapshot at run time (D1).
- **Don't change scoring criteria** to make a result look better. A criteria change needs a
  recorded decision in SPEC §9 with the old version kept.
- **Keep every run**, including failed or odd ones. Runs use my seat's usage limits.
- **Simulation label** on every output: *"Simulation — not statements by Federal Reserve
  officials."* Never present agent text as a real participant's words.
- **Public sources only.** No logins, respect rate limits. The FRED key is read from `FRED_API_KEY`
  or the git-ignored `.env` (`scripts/secrets_env.py`); never print, log, or commit it, and never
  ask the owner to paste it into chat. Run `git status` before every commit to confirm `.env` is absent. No Bloomberg screenshots or exports in the repo.

## Layout

| Path | Contents |
| --- | --- |
| `scripts/` | Collection, validation, freeze, and scoring scripts |
| `data/snapshots/<meeting>[-<variant>]/` | Dated inputs + `manifest.json` + freeze hash |
| `data/market-pricing.csv` | Hand-recorded market probabilities, with sources |
| `.claude/skills/` | Member skills, meeting runner, statement writer, scorer |
| `results/<snapshot>/run-<n>/` | Run outputs (SPEC §5) |
| `tests/` | Checks and `spot-checks.md` (my manual verification) |

## Commands

Python 3.9+ standard library only so far. Run from the repo root.

| Task | Command |
| --- | --- |
| Run all tests | `python3 -m unittest discover -s tests -v` |
| Register a meeting | `python3 scripts/snapshot.py add-meeting --start YYYY-MM-DD --end YYYY-MM-DD [--sep] [--variant NAME] [--data-cutoff blackout]` |
| Show every snapshot's cutoffs | `python3 scripts/snapshot.py cutoffs` |
| Create a snapshot folder | `python3 scripts/snapshot.py init <snapshot>` |
| Collect Fed records (statement, SEP, votes, roster) | `python3 scripts/collect_fed_records.py <snapshot> [--refresh]` |
| Collect voters' speeches, testimony, dissent statements | `python3 scripts/collect_speeches.py <snapshot> [--refresh]` |
| Collect economic data as first known (needs FRED key in `.env`) | `python3 scripts/collect_econ_data.py <snapshot> [--refresh]` |
| Build member skills from `profiles/` (checks citations, quotes, no hindsight) | `python3 scripts/build_member_skills.py` |
| Check a member skill's output against its snapshot | `python3 scripts/check_member_output.py <snapshot-dir> <run-dir>` |
| Build the briefing and member digests for a snapshot (D25) | `python3 scripts/build_digests.py <snapshot>` |
| Assemble one member's run packet | `python3 scripts/build_run_packet.py <snapshot> <surname> <out-file>` |
| Chair step (D32): packet, check, score | `python3 scripts/chair.py packet|check|score …` |
| Statement writer (#8): packet, check, score | `python3 scripts/statement.py packet|check|score …` |
| Committee run steps (#9; see `.claude/skills/meeting-runner/SKILL.md`) | `python3 scripts/runner.py prepare|chair|second|decision|assemble …` |
| Score member runs with D31 baselines | `python3 scripts/score_member_runs.py <run-name> <surname> …` |
| Verify all snapshots and rewrite the report | `python3 scripts/verify_snapshot.py [<snapshot> ...]` |
| Check a snapshot against its cutoffs | `python3 scripts/snapshot.py validate <snapshot>` |
| Freeze (validates first; one time only) | `python3 scripts/snapshot.py freeze <snapshot>` |
| Verify before a run (hash + validation) | `python3 scripts/snapshot.py verify <snapshot>` |

Snapshot format and item types: [data/snapshots/README.md](data/snapshots/README.md). Collection
scripts add items with `snapshot.add_item(...)`. **Freezing is my decision** — don't freeze a
real snapshot unless the issue says to.
