"""Checks for the automated verifier (D17) and dissent labels (D16).

Each test breaks a copy of a real snapshot in one way and confirms the matching check FAILS,
so a passing report means something. Offline: the Fed page is served from tests/fixtures.
Run: python3 -m unittest discover -s tests -v
"""

import json
import shutil
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collect_fed_records as collector  # noqa: E402
import snapshot as snap  # noqa: E402
import verify_snapshot as vs  # noqa: E402
from checks import fed_records as fr  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures" / "fed"
NAME = "2026-09-16"  # previous statement is July 29, saved as a fixture


class BrokenSnapshotTests(unittest.TestCase):
    def setUp(self):
        src = snap.SNAPSHOTS_DIR / NAME
        if not (src / "items").exists():
            self.skipTest("September snapshot not collected")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / NAME
        shutil.copytree(src, self.dir)
        self._fetch = collector.fetch
        collector.fetch = lambda url, refresh=False: ((FIX / url.rsplit("/", 1)[1]).read_text(), "")

    def tearDown(self):
        collector.fetch = self._fetch
        self.tmp.cleanup()

    def ctx(self):
        return vs.Context(NAME, self.dir, snap.load_meetings()[NAME], snap.read_manifest(self.dir))

    def edit_json(self, rel, fn):
        p = self.dir / rel
        data = json.loads(p.read_text())
        fn(data)
        p.write_text(json.dumps(data))

    def statuses(self, check):
        return {r.check: r.status for r in check(self.ctx())}

    def test_real_snapshot_passes_everything(self):
        results = [r for check in [vs.core_checks] + fr.CHECKS for r in check(self.ctx())]
        self.assertEqual([r for r in results if r.status == vs.FAIL], [])

    def test_vote_count_mismatch_fails(self):
        self.edit_json("items/fed_records/vote-record-2026-07-29.json", lambda v: v.update(vote_against=2))
        self.assertEqual(self.statuses(fr.check_votes)["Vote counts add up"], vs.FAIL)

    def test_dissenter_missing_from_roster_fails(self):
        self.edit_json("items/fed_records/roster.json", lambda r: r["voters"].remove("Lorie K. Logan"))
        results = fr.check_dissenters_in_roster(self.ctx())
        self.assertEqual(results[0].status, vs.FAIL)
        self.assertIn("Lorie K. Logan", results[0].detail)

    def test_roster_without_chair_or_twelve_fails(self):
        self.edit_json("items/fed_records/roster.json", lambda r: r.update(chair=None))
        self.assertEqual(self.statuses(fr.check_roster)["Roster has 12 voters including the Chair"], vs.FAIL)
        self.edit_json("items/fed_records/roster.json", lambda r: (r.update(chair="Kevin Warsh"), r["voters"].pop()))
        self.assertEqual(self.statuses(fr.check_roster)["Roster has 12 voters including the Chair"], vs.FAIL)

    def test_sep_dot_count_and_median_errors_fail(self):
        sep = "items/fed_records/sep-2026-06-17.json"
        self.edit_json(sep, lambda s: s["dots"]["2026"].update({"5.000": 1}))
        st = self.statuses(fr.check_sep)
        self.assertEqual(st["SEP 2026-06-17 dot counts match participant count"], vs.FAIL)
        shutil.copy(snap.SNAPSHOTS_DIR / NAME / sep, self.dir / sep)
        self.edit_json(sep, lambda s: s["variables"]["Federal funds rate"]["median"].update({"2026": "4.4"}))
        st = self.statuses(fr.check_sep)
        self.assertEqual(st["SEP 2026-06-17 medians recomputed from dots match Table 1"], vs.FAIL)

    def test_one_changed_word_in_statement_fails(self):
        p = self.dir / "items/fed_records/statement-2026-07-29.md"
        p.write_text(p.read_text().replace("solid pace", "strong pace"))
        results = fr.check_statement_text(self.ctx())
        self.assertEqual(results[0].status, vs.FAIL)
        self.assertIn("paragraph 3", results[0].detail)

    def test_unlabeled_dissent_needs_owner(self):
        self.edit_json("items/fed_records/vote-record-2026-07-29.json",
                       lambda v: v["dissents"][0].update(lean="unclassified"))
        self.assertEqual(self.statuses(fr.check_votes)["Dissent type and lean labeled"], vs.NEEDS_YOU)

    def test_late_item_fails_core_check(self):
        m = snap.read_manifest(self.dir)
        m["items"][0]["published_at"] = "2026-09-20"
        snap.write_manifest(self.dir, m)
        self.assertEqual(vs.core_checks(self.ctx())[0].status, vs.FAIL)


class ParticipantNoteTests(unittest.TestCase):
    def test_parses_missing_horizons(self):
        note = ("Eighteen participants submitted information in conjunction with the September 15–16, 2026, "
                "meeting; one of these 18 participants did not submit projections for 2028 and 2029.")
        self.assertEqual(fr.expected_participants(note, ["2026", "2027", "2028", "2029", "Longer run"]),
                         {"2026": 18, "2027": 18, "2028": 17, "2029": 17, "Longer run": 18})

    def test_longer_run_and_unknown(self):
        note = ("Nineteen participants submitted information in conjunction with the March 17–18, 2027, meeting; "
                "two of these 19 participants did not submit longer-run projections.")
        self.assertEqual(fr.expected_participants(note, ["2027", "Longer run"]), {"2027": 19, "Longer run": 17})
        self.assertIsNone(fr.expected_participants("Many participants submitted", ["2027"]))

    def test_median_even_and_odd(self):
        self.assertEqual(fr.recomputed_median({"4.125": 12, "4.375": 4, "3.875": 2}), Fraction(33, 8))
        self.assertEqual(fr.recomputed_median({"1.0": 1, "2.0": 1}), Fraction(3, 2))


class DissentLabelTests(unittest.TestCase):
    """D16: every dissent has a type (rate/guidance) and a lean (hawkish/dovish)."""

    def label(self, reason, change):
        return collector.classify_dissent(reason, collector.preferred_change(reason), change)

    def test_rate_dissents(self):
        self.assertEqual(self.label("preferred to raise the target range for the federal funds rate by 1/4 "
                                    "percentage point at this meeting", Fraction(0)),
                         {"type": "rate", "lean": "hawkish"})
        self.assertEqual(self.label("preferred to lower the target range for the federal funds rate by 1/2 "
                                    "percentage point at this meeting", Fraction(-1, 4)),
                         {"type": "rate", "lean": "dovish"})
        self.assertEqual(self.label("preferred no change to the target range for the federal funds rate at "
                                    "this meeting", Fraction(-1, 4)),
                         {"type": "rate", "lean": "hawkish"})

    def test_april_2026_guidance_hawkish(self):
        self.assertEqual(self.label("supported maintaining the target range for the federal funds rate but did "
                                    "not support inclusion of an easing bias in the statement at this time",
                                    Fraction(0)),
                         {"type": "guidance", "lean": "hawkish"})

    def test_guidance_dovish_and_unclear(self):
        self.assertEqual(self.label("preferred that the statement include an easing bias", Fraction(0)),
                         {"type": "guidance", "lean": "dovish"})
        self.assertEqual(self.label("did not support the inclusion of a tightening bias", Fraction(0)),
                         {"type": "guidance", "lean": "dovish"})
        # Objecting to *removing* a tightening bias is hawkish; keyword rules get double negatives
        # wrong, so these go to the owner instead of being guessed.
        self.assertEqual(self.label("did not support the removal of the tightening bias", Fraction(0)),
                         {"type": "guidance", "lean": "unclassified"})
        self.assertEqual(self.label("preferred different language about the balance sheet", Fraction(0))["lean"],
                         "unclassified")


if __name__ == "__main__":
    unittest.main()
