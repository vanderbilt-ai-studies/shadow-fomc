"""Checks for the run-the-next-meeting status command (scripts/next_meeting.py).

Run: python3 -m unittest discover -s tests -v
"""

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import next_meeting as nm  # noqa: E402
import snapshot as snap  # noqa: E402

MEETING = {"meeting_start": "2031-03-18", "meeting_end": "2031-03-19", "sep": True, "data_cutoff": "night_before"}
NAME = "2031-03-19"


class StatusTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "data").mkdir()
        self.meetings = {NAME: MEETING}
        self.before = datetime(2031, 3, 1, 12, tzinfo=snap.ET)

    def tearDown(self):
        self.tmp.cleanup()

    def status(self, now=None, runs=None):
        return nm.steps(NAME, self.meetings, runs, repo_root=self.root, now=now or self.before)

    def test_unknown_meeting_says_how_to_register_it(self):
        ss = nm.steps("2031-04-30", self.meetings, repo_root=self.root, now=self.before)
        self.assertEqual(len(ss), 1)
        self.assertIn("add-meeting", ss[0].command)
        self.assertIn("--end 2031-04-30", ss[0].command)

    def test_a_new_meeting_starts_at_creating_the_snapshot(self):
        nx = nm.next_step(self.status())
        self.assertEqual(nx.n, 2)
        self.assertIn(f"snapshot.py init {NAME}", nx.command)

    def test_steps_tick_off_from_files_and_speeches_wait_for_the_blackout(self):
        sdir = self.root / "data" / "snapshots" / NAME
        items = [{"type": t, "path": ""} for t in ("statement", "minutes", "vote_record", "roster")]
        sdir.mkdir(parents=True)
        (sdir / snap.MANIFEST).write_text(json.dumps({"items": items}))
        ss = self.status()
        self.assertTrue(ss[2].done)
        nx = nm.next_step(ss)
        self.assertEqual(nx.n, 4)
        self.assertTrue(any(n.startswith("not yet") for n in nx.notes))
        after_blackout = snap.compute_cutoffs(MEETING).fed_communication + timedelta(hours=1)
        self.assertFalse(nm.next_step(self.status(now=after_blackout)).notes)

    def test_provisional_economic_data_is_not_done(self):
        sdir = self.root / "data" / "snapshots" / NAME
        (sdir / "items").mkdir(parents=True)
        (sdir / "items" / "X.json").write_text(json.dumps({"provisional": True}))
        (sdir / snap.MANIFEST).write_text(json.dumps({"items": [{"type": "economic_data", "path": "items/X.json"}]}))
        econ = [s for s in self.status() if s.n == 6][0]
        self.assertFalse(econ.done)
        self.assertIn("provisional", econ.detail)

    def test_runs_count_against_the_wanted_number_and_pooling_appears_only_for_repeats(self):
        for i in (1, 2):
            d = self.root / "results" / NAME / f"run-{i}"
            d.mkdir(parents=True)
            (d / "run.json").write_text("{}")
        ss = self.status(runs=3)
        run_step = [s for s in ss if s.n == 10][0]
        self.assertFalse(run_step.done)
        self.assertIn("2 of 3", run_step.detail)
        self.assertTrue(any(s.n == 11 for s in ss))
        self.assertFalse(any(s.n == 11 for s in self.status(runs=1)))

    def test_not_a_git_folder_is_not_reported_as_published(self):
        d = self.root / "results" / NAME / "run-1"
        d.mkdir(parents=True)
        (d / "run.json").write_text("{}")
        pub = [s for s in self.status(runs=1) if s.n == 12][0]
        self.assertIsNot(pub.done, True)

    def test_default_run_counts(self):
        self.assertEqual(nm.default_runs("x-early"), 2)
        self.assertEqual(nm.default_runs("x-final"), 3)
        self.assertEqual(nm.default_runs("x"), 1)


class SetupTests(unittest.TestCase):
    def test_the_key_value_is_never_shown(self):
        secret = "do-not-print-this-value"
        cs = nm.setup_checks(env={"FRED_API_KEY": secret}, dotenv=Path("/nonexistent/.env"))
        key = [c for c in cs if c.name == "FRED API key"][0]
        self.assertTrue(key.ok)
        self.assertNotIn(secret, nm.render_setup(cs))

    def test_a_missing_key_says_where_to_get_one(self):
        cs = nm.setup_checks(env={}, dotenv=Path("/nonexistent/.env"))
        key = [c for c in cs if c.name == "FRED API key"][0]
        self.assertFalse(key.ok)
        self.assertIn("fred.stlouisfed.org", key.note)


if __name__ == "__main__":
    unittest.main()
