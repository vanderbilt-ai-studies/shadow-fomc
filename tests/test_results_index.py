"""results/INDEX.md names every run's inputs, code commit and raw output, and must match the runs (#30)."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import results_index  # noqa: E402


class ResultsIndexTests(unittest.TestCase):
    def test_index_is_current(self):
        self.assertEqual((ROOT / "results" / "INDEX.md").read_text(), results_index.build(),
                         "results/INDEX.md is out of date: run python3 scripts/results_index.py")

    def test_every_run_is_listed_with_its_commit(self):
        text = (ROOT / "results" / "INDEX.md").read_text()
        for run in sorted(ROOT.glob("results/*/run-*/run.json")):
            self.assertIn(f"### {run.parent.relative_to(ROOT).as_posix()}", text)
        self.assertNotIn("does not match", text)
        self.assertNotIn("not committed yet", text)


if __name__ == "__main__":
    unittest.main()
