#!/usr/bin/env python3
"""Build member skills from profiles/<surname>.md + profiles/_run-section.md (issue #5).

Writes .claude/skills/member-<surname>/SKILL.md so every member shares the same "How to run"
text. Before writing, checks each profile against the earliest backtest snapshot:
  - every [item-id] it cites exists in that snapshot (so it predates that snapshot's cutoffs),
  - evidence_through is before that snapshot's Fed-communication cutoff (no hindsight, D1),
  - every "quoted phrase" appears word for word in one of the items cited on the same line.

Usage:
    python3 scripts/build_member_skills.py [--check-only] [--against <snapshot>]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

PROFILES = snap.REPO_ROOT / "profiles"
SKILLS = snap.REPO_ROOT / ".claude" / "skills"


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(s.split()).lower()


def check_profile(path: Path, against: str) -> List[str]:
    text = path.read_text()
    d = snap.SNAPSHOTS_DIR / against
    manifest = snap.read_manifest(d)
    items = {i["id"]: i for i in manifest["items"]}
    cutoff = datetime.fromisoformat(manifest["cutoffs"]["fed_communication"]).date()
    problems = []
    m = re.search(r"`evidence_through`: (\d{4}-\d{2}-\d{2})", text)
    if not m:
        problems.append("no evidence_through date")
    elif date.fromisoformat(m.group(1)) >= cutoff:
        problems.append(f"evidence_through {m.group(1)} is not before the {against} cutoff {cutoff}")
    if not re.search(r"`profile_version`: \d{4}-\d{2}-\d{2}", text):
        problems.append("no profile_version date")
    # A quote's support may be cited later in the same bullet, so check per bullet/paragraph.
    blocks = re.split(r"\n(?=- |\n|#)", text)
    for block in blocks:
        cited = re.findall(r"\[([a-z]+:[^\]\s]+)\]", block)
        for c in cited:
            if c not in items:
                problems.append(f"cites {c}, which is not in snapshot {against}")
        for quote in re.findall(r'"([^"]{12,})"', block):
            q = norm(quote)
            sources = [items[c] for c in cited if c in items]
            if not sources:
                problems.append(f'quote without a citation: "{quote[:60]}"')
                continue
            if not any(q in norm((d / s["path"]).read_text()) for s in sources):
                problems.append(f'quote not found in its cited items: "{quote[:70]}"')
    return problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--against", default=None, help="snapshot to check against (default: the earliest registered, "
                        "or a profile's own `first_meeting`)")
    args = parser.parse_args(argv)
    explicit = args.against is not None
    if args.against is None:  # the earliest meeting is the strictest no-hindsight test (D1, D14)
        meetings = snap.load_meetings()
        args.against = min(meetings, key=lambda n: (meetings[n]["meeting_start"], n))
    default_against = args.against
    run_section = (PROFILES / "_run-section.md").read_text()
    failed = False
    for profile in sorted(p for p in PROFILES.glob("*.md") if not p.name.startswith("_")):
        # A member added later (e.g. after the January voter rotation) is checked against the first meeting
        # it is used in, named in its profile as `first_meeting`; profiles without it keep the default.
        own = re.search(r"`first_meeting`: (\S+)", profile.read_text())
        args.against = own.group(1) if (own and not explicit) else default_against
        problems = check_profile(profile, args.against)
        name = profile.stem
        if problems:
            failed = True
            print(f"{name}: {len(problems)} problem(s)")
            for p in problems:
                print(f"  - {p}")
            continue
        print(f"{name}: profile checks pass against {args.against}")
        if not args.check_only:
            out = SKILLS / f"member-{name}" / "SKILL.md"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(profile.read_text().rstrip() + "\n\n" + run_section)
            print(f"  wrote {out.relative_to(snap.REPO_ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
