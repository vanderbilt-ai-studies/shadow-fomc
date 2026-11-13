#!/usr/bin/env python3
"""Assemble one member's run packet: skill + shared briefing + member digest (D25).

Usage:
    python3 scripts/build_run_packet.py <snapshot> <surname> <out-file>
The packet is one file, so a member run needs a single read. Prints its size in tokens (chars/4).
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

OUTPUT_INSTRUCTIONS = """
## Output for this run (packet mode)
Write your outputs yourself; nothing will be transcribed (D27). In a single message, make two Write
calls: `prediction.json` (format above) and `reasoning.md` (at most 400 words, item ids in brackets,
ending with the simulation label), both in the output folder named in your task. Then reply with one
line: `done`. Cite only item ids that appear in this packet.
"""


def build(snapshot: str, surname: str) -> str:
    skill = (snap.REPO_ROOT / ".claude" / "skills" / f"member-{surname}" / "SKILL.md").read_text()
    skill = re.sub(r"^---\n.*?\n---\n", "", skill, flags=re.S)  # frontmatter isn't needed in a packet
    folder = snap.REPO_ROOT / "data" / "digests" / snapshot
    manifest = snap.read_manifest(snap.SNAPSHOTS_DIR / snapshot)
    head = (f"# RUN PACKET — {surname} — snapshot `{snapshot}`\n\nMODE = standalone. "
            f"Meeting has an SEP: {'yes' if manifest['meeting'].get('sep') else 'no'}. "
            f"Cutoffs: Fed communication {manifest['cutoffs']['fed_communication'][:10]}, data {manifest['cutoffs']['data'][:10]}.\n")
    return "\n\n".join([head, skill.strip(), OUTPUT_INSTRUCTIONS.strip(),
                        (folder / "briefing.md").read_text().strip(), (folder / f"{surname}.md").read_text().strip()]) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    text = build(sys.argv[1], sys.argv[2])
    Path(sys.argv[3]).write_text(text)
    print(f"{sys.argv[3]}: ≈ {len(text) // 4:,} tokens")
