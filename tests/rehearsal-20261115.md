# Rehearsal 2026-11-15 — stage 1 only (#13, D37)

**Rehearsal, not a prediction (D15).** Stage 2 (a full rehearsal committee run) is skipped under D37: the September and October fresh runs already exercised the full pipeline, and tokens are reserved for December. Stage 1 built a December snapshot as of today with README commands, validated, froze and verified it, assembled a dry run from stored outputs with **no model calls**, then deleted the test snapshot.

Snapshot: `2026-12-09-rehearsal-20261115` (Fed-communication cutoff 2026-11-28, data cutoff 2026-12-08; collected 2026-11-15, so nothing later can be in it). Frozen sha256 `c3d2e2dab69814a5777fc337b0e60d23469bad0a010b8d98dc268cbdbe528cb0`, 112 items. Code version `6cc63b4` (plus the runner fix below).

## Steps and timings

| # | Step (README command) | Time | Result |
| --- | --- | --- | --- |
| 1 | `snapshot.py add-meeting --start 2026-12-08 --end 2026-12-09 --sep --variant rehearsal-20261115` | 0.1 s | registered |
| 2 | `snapshot.py init 2026-12-09-rehearsal-20261115` | 0.1 s | created |
| 3 | `collect_fed_records.py <snapshot>` | 2 s | 13 items; roster from the September minutes (expected, see below) |
| 4 | `collect_speeches.py <snapshot>` | 3 s | 12 voters collected (D19 12-month windows for Warsh, Hammack, Jefferson, Kashkari, Paulson, Powell) |
| 5 | `collect_econ_data.py <snapshot>` | 21 s | 8 series; PROVISIONAL (as-of target 2026-12-07 is in the future) |
| 6 | `build_digests.py <snapshot>` | 4 s | briefing + 12 digests |
| 7 | `snapshot.py validate` / `freeze` / `verify` | 0.1 s each | validate OK, frozen, verify OK (112 items) |
| 8 | `runner.py prepare <snapshot> <run>` (frozen; no `--allow-unfrozen`) | 0.1 s | 12 packets, 625 KB total |
| 9 | Round 1: **stored** October fresh-run member outputs copied into `members/*/out` (no model calls) | — | — |
| 10 | `runner.py chair` + `runner.py second` | 0.2 s | D33 hold (absolute majority), D32 +25; second calls listed: Hammack, Kashkari |
| 11 | Stored October second-call outputs copied; `runner.py decision` | <1 s | hold, 10–2; statement packet built |
| 12 | Stored October statement output copied; `runner.py assemble --kind=rehearsal` | <1 s | statement check pass (8 of 11 sentences kept word for word) |
| 13 | `score_committee.py <snapshot> <run>` | <1 s | **refused**: "a rehearsal run; rehearsals are never scored" (exit 1), as #13 requires |
| 14 | Delete the test snapshot (see problem 2) | manual | removed snapshot, registry entry, spot-check block, collection log, digests, dry-run folder; `verify_snapshot.py` rerun |

Collection was fast because `data/.cache/` already held most pages; on December 7–8 allow more time if the cache is cold (the econ step is the slowest because FRED vintages are fetched live).

## Expected-missing (not errors)

- **October minutes** (due about Nov 18): the roster falls back to the September minutes' voters; verification shows this as NEEDS YOU. Rerun `collect_fed_records.py … --refresh` after the minutes.
- **November data releases** (jobs report, CPI, PCE for October/November where not yet out): the econ step marks the snapshot provisional with "rerun on or after 2026-12-07". Latest values collected: UNRATE/PAYEMS/CPI October, PCE September, GDP Q3.
- **Speeches after today** (through the Nov 28 blackout) are not in it; `collect_speeches.py --refresh` after the blackout begins.

## Problems found

1. **Rehearsal label missing from `statement.md` and `statement.diff`.** `prediction.json`, `transcript.md` and `run.json` said rehearsal; the two statement copies did not. **Fixed** (trivial): `runner.py assemble` now prepends "REHEARSAL — not a prediction; never scored (D15)." to both when `--kind=rehearsal`. Re-assembled: all five outputs carry the label; runner tests pass.
2. **No command removes a snapshot.** A snapshot leaves files in six places: `data/snapshots/<name>/`, its `data/meetings.json` entry, a block in `tests/spot-checks.md`, `data/collection-logs/<name>-*.json`, `data/digests/<name>/`, and `results/<name>/`, plus its rows in `tests/verification-report.md`. Workaround: removed each by hand (registry and spot-checks restored from git, the rest deleted) and reran `scripts/verify_snapshot.py`. Not needed for December; a `snapshot.py remove` command would be a small follow-up if rehearsals recur.
3. **The scorer did not previously refuse rehearsal runs** (#13 criterion). **Fixed** in this change: `score_committee.py` refuses any run whose `run.json` kind is `rehearsal`.

No step needed a manual workaround beyond problem 2; every collection and run command came from the README.

*Simulation — not statements by Federal Reserve officials.*
