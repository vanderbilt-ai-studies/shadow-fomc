"""The scoring files must match their lock (issue #18): the agent improving the predictions must not
edit what scores them. A change needs a recorded decision and a new lock (`scorer_lock.py write`).

Run: python3 -m unittest discover -s tests -v
"""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import scorer_lock as sl  # noqa: E402
import snapshot as snap  # noqa: E402


class ScorerLockTests(unittest.TestCase):
    def test_scoring_files_match_the_lock(self):
        self.assertEqual(sl.problems(), [], sl.status_line())

    def test_lock_covers_every_scoring_file_and_keeps_history(self):
        locks = json.loads(sl.LOCK.read_text())["locks"]
        self.assertEqual(sorted(locks[-1]["files"]), sorted(sl.FILES))
        self.assertEqual(locks[0]["decision"], "D43")

    def test_a_one_byte_edit_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for f in sl.FILES:
                (root / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(snap.REPO_ROOT / f, root / f)
            self.assertEqual(sl.problems(root), [])
            target = root / "scripts" / "score_committee.py"
            target.write_bytes(target.read_bytes() + b" ")
            self.assertEqual(sl.problems(root), ["scripts/score_committee.py"])
            self.assertIn("CHANGED", sl.status_line(root))
            (root / "scripts" / "chair.py").unlink()
            self.assertIn("scripts/chair.py (missing)", sl.problems(root))


if __name__ == "__main__":
    unittest.main()
