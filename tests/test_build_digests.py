"""Checks for the digest builder's key-stance selection (D27).

Run: python3 -m unittest discover -s tests -v
"""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_digests as bd  # noqa: E402
import snapshot as snap  # noqa: E402
import stance  # noqa: E402


class KeyStanceTieBreakTests(unittest.TestCase):
    SNAPSHOT = "2026-12-09-early"
    MEMBER = "John C. Williams"

    def setUp(self):
        self.dir = snap.SNAPSHOTS_DIR / self.SNAPSHOT
        if not (self.dir / "manifest.json").exists():
            self.skipTest("early December snapshot not collected")
        notes_file = snap.REPO_ROOT / "data" / "member-notes.json"
        self.notes = json.loads(notes_file.read_text()).get("members", {}) if notes_file.exists() else {}

    def test_equal_scores_keep_the_newer_sentence(self):
        """Three Williams sentences tie at the cut; the newer one (Mar 30) must be kept, matching the
        D27 verification check (was oldest-first until 2026-11-29)."""
        text = bd.build_member_digest(self.dir, self.MEMBER, self.notes)
        key = text.split("### Key stance statements", 1)[1].split("\n\n", 1)[0]
        items = snap.read_manifest(self.dir)["items"]
        cands = []
        for i in bd.member_items(items, self.MEMBER):
            src = (self.dir / i["path"]).read_text()
            cands += [(s, i["published_at"]) for s in stance.strongest(bd.sentences(bd.body_of(src)), 3)]
        cut = sorted(stance.score(s) for s, _ in cands)[-bd.KEY_STANCE]
        tied = [(s, d) for s, d in cands if stance.score(s) == cut]
        if len(tied) < 2:
            self.skipTest("no tie at the cut in this snapshot")
        newest = max(tied, key=lambda x: x[1])
        self.assertIn(newest[0], key)


if __name__ == "__main__":
    unittest.main()
