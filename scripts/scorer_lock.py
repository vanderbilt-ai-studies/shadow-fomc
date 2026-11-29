#!/usr/bin/env python3
"""Scorer integrity lock (issue #18).

The files that score the predictions (and their tests) are fingerprinted at the commit where the
evaluation standards were approved (D43). `tests/test_scorer_lock.py` fails if any of them changes, and
the headline report states whether the scorer still matches. Changing a scoring file needs a recorded
decision in SPEC §9; then `write` appends a new lock and every earlier lock is kept.

Usage:
    python3 scripts/scorer_lock.py check
    python3 scripts/scorer_lock.py write <commit> <decision-id>   (hashes the files as they are in <commit>)
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

LOCK = snap.REPO_ROOT / "tests" / "scorer-lock.json"
FILES = [
    "scripts/score_committee.py",    # rate, votes, dissents, statement, dots scores vs baselines
    "scripts/score_member_runs.py",  # member votes and dissent Brier; actual outcomes
    "scripts/pool_runs.py",          # D35 pooled official prediction
    "scripts/chair.py",              # D33 official rule, D36 tie-break
    "scripts/statement.py",          # D3 statement similarity and changed sentences
    "scripts/market_pricing.py",     # market baseline (D2)
    "scripts/check_member_output.py",
    "tests/test_score_committee.py",
    "tests/test_pool_runs.py",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def current(lock_path: Path = LOCK) -> dict:
    return json.loads(lock_path.read_text())["locks"][-1]


def problems(root: Path = snap.REPO_ROOT, lock_path: Path = LOCK) -> List[str]:
    """Files whose content differs from the current lock (empty list = unchanged)."""
    lock = current(lock_path)
    out = []
    for f, h in lock["files"].items():
        p = root / f
        if not p.exists():
            out.append(f"{f} (missing)")
        elif sha(p.read_bytes()) != h:
            out.append(f)
    return out


def status_line(root: Path = snap.REPO_ROOT, lock_path: Path = LOCK) -> str:
    lock = current(lock_path)
    bad = problems(root, lock_path)
    where = f"commit {lock['commit'][:7]} ({lock['decision']})"
    if not bad:
        return f"Scorer lock: all {len(lock['files'])} scoring files unchanged since {where}."
    return f"Scorer lock: **CHANGED since {where}**: {', '.join(bad)}."


def write(commit: str, decision: str, lock_path: Path = LOCK) -> dict:
    full = subprocess.run(["git", "rev-parse", commit], cwd=snap.REPO_ROOT, capture_output=True, text=True,
                          check=True).stdout.strip()
    files = {}
    for f in FILES:
        blob = subprocess.run(["git", "show", f"{full}:{f}"], cwd=snap.REPO_ROOT, capture_output=True, check=True).stdout
        files[f] = sha(blob)
    data = json.loads(lock_path.read_text()) if lock_path.exists() else {"locks": []}
    data["locks"].append({"commit": full, "decision": decision, "files": files})
    lock_path.write_text(json.dumps(data, indent=2) + "\n")
    return data["locks"][-1]


def main(argv: List[str]) -> int:
    if argv[:1] == ["check"]:
        print(status_line())
        return 1 if problems() else 0
    if argv[:1] == ["write"] and len(argv) == 3:
        lock = write(argv[1], argv[2])
        print(f"locked {len(lock['files'])} files at {lock['commit'][:7]} ({lock['decision']})")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
