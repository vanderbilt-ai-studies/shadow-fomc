---
name: meeting-runner
description: Run a full Shadow FOMC committee meeting for one snapshot (issue #9; D29, D32). Use when the owner asks for a committee run, a rehearsal, or a backtest run of a meeting. Simulation only.
---

# Meeting runner

**Simulation — not statements by Federal Reserve officials.** Every output carries that label.

This skill is for the agent orchestrating a run. `scripts/runner.py` does every deterministic step; you
make the model calls, each as a separate subagent that reads one packet file and writes its own outputs
(no transcribing; D27). Ask the owner before any run that goes through the full committee more than once
(CLAUDE.md), and before a real (non-rehearsal) run, confirm that the snapshot is frozen.

## Steps (RUN = results/<snapshot>/run-<n>)

1. **Prepare:** `python3 scripts/runner.py prepare <snapshot> RUN` (verifies the frozen snapshot's hash,
   builds one packet per voter).
2. **Round 1 — one call per voter (D29):** for each `RUN/members/<surname>/packet.md`, start a subagent:
   "Read this one file with a single Read call: <packet>. Use no other files and no web. Reason only from
   the packet; if you recall what the FOMC actually decided at or after this meeting, ignore it. Follow the
   packet's 'Output for this run (packet mode)' section exactly. The output folder is: <…/out>". Run them
   in parallel; record each one's token usage.
3. **Chair (D33 official, D32 comparison):** `python3 scripts/runner.py chair <snapshot> RUN` computes both
   rules from the same first-round outputs, with no model call: D33 = the majority of preferred policies (ties to the
   Chair's preference); D32 = broadest support. It writes `RUN/chair/out/proposal.json` (D33) and
   `comparison.json` (both). The statement writer handles statement guidance.
4. **Second calls (D29):** `python3 scripts/runner.py second <snapshot> RUN` lists members whose rule is
   `unclear` for the proposal and builds their second packets; run one subagent per listed member on
   `RUN/members/<surname>/second/packet.md` → `…/second/out`. The list is logged in `RUN/second-calls.json`.
5. **Decision and statement (#8):** `python3 scripts/runner.py decision <snapshot> RUN`, then one subagent on
   `RUN/statement/packet.md` → `RUN/statement/out`.
6. **Assemble:** `python3 scripts/runner.py assemble <snapshot> RUN --kind=prediction|rehearsal|backtest --model=<the model id the member subagents ran on>`
   writes `prediction.json`, `transcript.md`, `statement.md`, `statement.diff`, `run.json`.
7. **Report** total tokens (sum of every subagent's usage), the second-call count, and, once the actual
   decision is known, the score against it and against the D31 baselines.

Model calls per run: 12 members + second calls + 1 statement writer (the Chair step is computed).

8. **Score** (once the actual decision is known): `python3 scripts/score_committee.py <snapshot> RUN --md RUN/score.md`.

## Plain-model baseline (D50, #26): once per official prediction, not per run

Every official (non-early) snapshot from `data/plain-baseline.json`'s first meeting on also gets the same task done
without the committee. Do it once, alongside the runs, before the decision:

1. `python3 scripts/plain_baseline.py prepare <snapshot>` writes `results/<snapshot>/plain-baseline/packet.md`.
2. One general-purpose subagent on the same model as the members: "Read this whole file: <packet>. It is <N> lines and
   one Read call won't show all of it. Read it in parts with offset and limit until the last line, then follow its
   instructions. The output folder is: <out>. Write only prediction.json and statement.md; read nothing else; in
   reasoning include 'I read all <N> lines of the packet.'" (December's first attempt was told to make one Read call,
   saw 360 of 934 lines, and was kept as failed.)
3. `python3 scripts/plain_baseline.py record <snapshot> --model=<model id> --tokens=<subagent tokens>`. If the check
   fails, keep the attempt in a labeled folder and make **one** labeled rerun. Never rerun to get a better answer.
4. After the decision: `python3 scripts/plain_baseline.py score <snapshot> --md results/<snapshot>/plain-baseline/score.md`.
