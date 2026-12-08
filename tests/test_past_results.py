"""Past run outputs never change (the continuity guard).

Every committed member output, prediction, transcript, statement and run record is listed with its sha256 in
tests/results-lock.json. New meetings add entries (python3 scripts/next_meeting.py lock-results); this test
fails if a locked file is edited or deleted. Scores and pooled summaries are not locked: they are written after
each decision.

Run: python3 -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import next_meeting as nm  # noqa: E402


class PastResultsTests(unittest.TestCase):
    def test_no_locked_run_output_changed_or_disappeared(self):
        chk = nm.lock_check()
        self.assertEqual(chk["changed"], [], "a past run output was edited; past results never change")
        self.assertEqual(chk["missing"], [], "a past run output was deleted; every run is kept")

    def test_the_lock_covers_the_december_prediction(self):
        locked = nm.lock_check()
        self.assertNotIn("results/2026-12-09-final/run-1/prediction.json", locked["new"] + locked["missing"])


if __name__ == "__main__":
    unittest.main()
