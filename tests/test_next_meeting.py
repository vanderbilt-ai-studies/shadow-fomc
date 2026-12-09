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

    def test_official_predictions_need_the_plain_baseline_d50(self):
        (self.root / "data" / "plain-baseline.json").write_text(json.dumps({"from_meeting": "2031-01-01"}))
        res = self.root / "results" / NAME
        for i in (1, 2, 3):
            (res / f"run-{i}").mkdir(parents=True)
            (res / f"run-{i}" / "run.json").write_text("{}")
        step10 = next(s for s in self.status(runs=3) if s.n == 10)
        self.assertFalse(step10.done)
        self.assertIn("plain-model baseline", step10.title)
        (res / "plain-baseline").mkdir()
        (res / "plain-baseline" / "run.json").write_text(json.dumps({"check": "pass"}))
        self.assertTrue(next(s for s in self.status(runs=3) if s.n == 10).done)
        early = dict(MEETING, data_cutoff="blackout")
        self.assertFalse(nm.plain_baseline_required("x-early", early, self.root))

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


class ContinuityTests(unittest.TestCase):
    """Calendar, new voters, scoring source, source checks and the past-results lock."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "data").mkdir()
        (self.root / "profiles").mkdir()
        for s in ("williams", "powell"):
            (self.root / "profiles" / f"{s}.md").write_text("x")
        (self.root / "data" / "member-sources.json").write_text(json.dumps({"presidents": {
            "John C. Williams": {"source": "ny"}, "Austan D. Goolsbee": {"source": "chi"}}}))

    def tearDown(self):
        self.tmp.cleanup()

    def _snapshot(self, name, voters, source, extra_items=()):
        d = self.root / "data" / "snapshots" / name
        (d / "items").mkdir(parents=True)
        (d / "items" / "roster.json").write_text(json.dumps({"voters": voters, "source": source}))
        items = [{"id": "fed:roster", "type": "roster", "path": "items/roster.json"}] + list(extra_items)
        (d / snap.MANIFEST).write_text(json.dumps({"items": items}))
        return d, items

    def test_new_voter_without_profile_or_collector_is_flagged(self):
        d, items = self._snapshot("2031-01-29", ["Jerome H. Powell", "John C. Williams", "Austan D. Goolsbee"],
                                  "minutes of 2030-12-10")
        rc = nm.roster_check(d, items, "2031-01-29", self.root)
        self.assertEqual(rc["no_profile"], ["Austan D. Goolsbee"])
        self.assertEqual(rc["no_source"], ["Austan D. Goolsbee"])
        self.assertTrue(rc["rotation"], "a January roster copied from December minutes should warn about rotation")

    def test_same_year_roster_with_profiles_is_clean(self):
        d, items = self._snapshot("2031-03-19", ["Jerome H. Powell", "John C. Williams"], "minutes of 2031-01-29")
        rc = nm.roster_check(d, items, "2031-03-19", self.root)
        self.assertEqual((rc["no_profile"], rc["no_source"], rc["rotation"]), ([], [], False))

    def test_outcome_comes_only_from_a_later_snapshot(self):
        self._snapshot("2031-03-19", [], "x")
        self.assertIsNone(nm.later_outcome_snapshot("2031-03-19", "2031-03-19", self.root))
        self._snapshot("2031-04-30", [], "x", [{"id": "fed:vote-record-2031-03-19", "type": "vote_record"}])
        self.assertEqual(nm.later_outcome_snapshot("2031-03-19", "2031-03-19", self.root), "2031-04-30")

    def test_next_meeting_skips_past_and_no_decision_meetings(self):
        cal = self.root / "cal.json"
        cal.write_text(json.dumps({"source_checked": "t", "meetings": [
            {"start": "2031-01-28", "end": "2031-01-29", "sep": False},
            {"start": "2031-02-10", "end": "2031-02-11", "sep": None, "policy_decision": False},
            {"start": "2031-03-18", "end": "2031-03-19", "sep": True}]}))
        m = nm.upcoming(datetime(2031, 1, 29, 15, tzinfo=snap.ET), cal)  # after the 2 p.m. decision
        self.assertEqual(m["end"], "2031-03-19")
        out = nm.render_next(m, {})
        self.assertIn("add-meeting --start 2031-03-18 --end 2031-03-19", out)
        self.assertIn("registered as", nm.render_next(m, {"2031-03-19": MEETING}).lower())
        self.assertIsNone(nm.upcoming(datetime(2031, 4, 1, tzinfo=snap.ET), cal))

    def test_check_sources_flags_changed_pages_and_missing_collectors(self):
        def fetch(url):
            return (200, "a page with nothing expected") if "fomccalendars" in url else (200, '"d" fomcminutes seriess')
        res = {r["name"]: r for r in nm.check_sources(fetch, self.root)}
        self.assertFalse(res["Fed meeting calendar"]["ok"])
        self.assertIn("looks different", res["Fed meeting calendar"]["note"])
        self.assertTrue(res["speeches for John C. Williams"]["ok"])
        self.assertFalse(res["speeches for Austan D. Goolsbee"]["ok"])
        self.assertTrue(all("api_key" not in (r.get("url") or "") for r in res.values()))

    def test_lock_adds_new_outputs_but_never_rewrites_old_ones(self):
        run = self.root / "results" / "2031-03-19" / "run-1"
        run.mkdir(parents=True)
        (run / "prediction.json").write_text("{}")
        (run / "score.md").write_text("scored later")
        lock = self.root / "lock.json"
        self.assertEqual(nm.lock_add_new(self.root, lock), 1, "score.md is not locked")
        self.assertEqual(nm.lock_check(self.root, lock), {"changed": [], "missing": [], "new": []})
        (run / "prediction.json").write_text('{"edited": true}')
        self.assertEqual(nm.lock_check(self.root, lock)["changed"], ["results/2031-03-19/run-1/prediction.json"])
        before = lock.read_text()
        nm.lock_add_new(self.root, lock)
        self.assertEqual(lock.read_text(), before, "an existing entry is never updated")


class FirstMeetingTests(unittest.TestCase):
    def test_profile_with_first_meeting_is_checked_against_it(self):
        import build_member_skills as bms
        with tempfile.TemporaryDirectory() as t:
            prof = Path(t)
            (prof / "_run-section.md").write_text("")
            (prof / "old.md").write_text("an existing member")
            (prof / "new.md").write_text("joined later\n`first_meeting`: 2031-01-29\n")
            seen = {}
            orig = (bms.PROFILES, bms.check_profile, bms.snap.load_meetings)
            bms.PROFILES = prof
            bms.check_profile = lambda path, against: seen.setdefault(path.stem, against) and []
            bms.snap.load_meetings = lambda: {"2030-09-17": {"meeting_start": "2030-09-16"},
                                              "2031-01-29": {"meeting_start": "2031-01-28"}}
            import contextlib, io
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(bms.main(["--check-only"]), 0)
            finally:
                bms.PROFILES, bms.check_profile, bms.snap.load_meetings = orig
        self.assertEqual(seen, {"old": "2030-09-17", "new": "2031-01-29"})


class RunnerModelTests(unittest.TestCase):
    def test_assemble_records_the_model_when_given(self):
        import shutil
        import runner
        src = Path(__file__).resolve().parent.parent / "results" / "2026-12-09-final" / "run-1"
        with tempfile.TemporaryDirectory() as t:
            run = Path(t) / "run"
            shutil.copytree(src, run)
            import contextlib, io
            with contextlib.redirect_stdout(io.StringIO()):
                runner.assemble("2026-12-09-final", run, "prediction", False, model="test-model-id")
            self.assertEqual(json.loads((run / "run.json").read_text())["model"], "test-model-id")
        self.assertNotIn("model", json.loads((src / "run.json").read_text()), "the committed run is untouched")


if __name__ == "__main__":
    unittest.main()
