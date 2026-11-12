"""Checks for issue #1: cutoffs, validation (including a deliberately late item), freeze/verify.

Run: python3 -m unittest discover -s tests -v
"""

import json
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import snapshot as s  # noqa: E402

ET = ZoneInfo("America/New_York")
MEETINGS = s.load_meetings()
RETRIEVED = "2026-12-08T09:00:00-05:00"


def item(id_, type_, published, path=None):
    return {
        "id": id_,
        "type": type_,
        "title": f"test {id_}",
        "source_url": "https://www.federalreserve.gov/test",
        "published_at": published,
        "retrieved_at": RETRIEVED,
        "path": path or f"items/{id_}.txt",
    }


class CutoffTests(unittest.TestCase):
    def test_december_final(self):
        c = s.compute_cutoffs(MEETINGS["2026-12-09-final"])
        self.assertEqual(c.fed_communication, datetime(2026, 11, 28, tzinfo=ET))  # start of Nov 28
        self.assertEqual(c.data, datetime(2026, 12, 8, tzinfo=ET))  # i.e. through end of Dec 7

    def test_december_early_freezes_data_with_speeches(self):
        c = s.compute_cutoffs(MEETINGS["2026-12-09-early"])
        self.assertEqual(c.fed_communication, datetime(2026, 11, 28, tzinfo=ET))
        self.assertEqual(c.data, datetime(2026, 11, 28, tzinfo=ET))

    def test_backtest_meetings(self):
        sep = s.compute_cutoffs(MEETINGS["2026-09-16"])
        self.assertEqual(sep.fed_communication, datetime(2026, 9, 5, tzinfo=ET))
        self.assertEqual(sep.data, datetime(2026, 9, 15, tzinfo=ET))
        octo = s.compute_cutoffs(MEETINGS["2026-10-28"])
        self.assertEqual(octo.fed_communication, datetime(2026, 10, 17, tzinfo=ET))
        self.assertEqual(octo.data, datetime(2026, 10, 27, tzinfo=ET))

    def test_blackout_is_always_a_saturday_8_to_14_days_before(self):
        for meeting in MEETINGS.values():
            start = datetime.fromisoformat(meeting["meeting_start"]).date()
            b = s.blackout_start(start).date()
            self.assertEqual(b.weekday(), 5)
            self.assertTrue(8 <= (start - b).days <= 14, (start, b))


class DateOnlyBlackoutBoundaryTests(unittest.TestCase):
    """A speech with a bare date is treated as the end of that day (D13).

    The Friday before each blackout must be INCLUDED; the blackout Saturday EXCLUDED.
    """

    CASES = [
        # snapshot, last included date (Friday), first excluded date (Saturday)
        ("2026-09-16", "2026-09-04", "2026-09-05"),
        ("2026-10-28", "2026-10-16", "2026-10-17"),
        ("2026-12-09-early", "2026-11-27", "2026-11-28"),
        ("2026-12-09-final", "2026-11-27", "2026-11-28"),
    ]

    def test_friday_included_saturday_excluded(self):
        for name, friday, saturday in self.CASES:
            with self.subTest(snapshot=name), tempfile.TemporaryDirectory() as tmp:
                d = Path(tmp) / name
                meeting = MEETINGS[name]
                s.init_snapshot(d, name, meeting)
                s.add_item(d, meeting, item("fri", "speech", friday), b"included")
                self.assertEqual(s.validate(d, meeting), [], f"{friday} should be included in {name}")
                with self.assertRaises(s.SnapshotError, msg=f"{saturday} should be excluded from {name}"):
                    s.add_item(d, meeting, item("sat", "speech", saturday), b"excluded")
                # and the validator catches it too if written directly
                (d / "items" / "sat.txt").write_bytes(b"excluded")
                m = s.read_manifest(d)
                m["items"].append(item("sat", "speech", saturday))
                s.write_manifest(d, m)
                errors = s.validate(d, meeting)
                self.assertEqual(len(errors), 1, errors)
                self.assertIn("'sat'", errors[0])

    def test_cases_match_computed_blackouts(self):
        for name, friday, saturday in self.CASES:
            with self.subTest(snapshot=name):
                b = s.compute_cutoffs(MEETINGS[name]).fed_communication
                self.assertEqual(b.date().isoformat(), saturday)
                self.assertEqual(b.weekday(), 5)


class ReusabilityTests(unittest.TestCase):
    """Nothing is tied to December: any meeting can be added by date and gets correct cutoffs."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.meetings_file = Path(self.tmp.name) / "meetings.json"
        self.meetings_file.write_text(json.dumps({"snapshots": {}}))

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_hypothetical_future_meeting(self):
        # A made-up Tuesday-Wednesday meeting; blackout = second Saturday before Tue Jan 26.
        name = s.add_meeting("2027-01-26", "2027-01-27", sep=False, path=self.meetings_file)
        self.assertEqual(name, "2027-01-27")
        meeting = s.load_meetings(self.meetings_file)[name]
        c = s.compute_cutoffs(meeting)
        self.assertEqual(c.fed_communication, datetime(2027, 1, 16, tzinfo=ET))
        self.assertEqual(c.data, datetime(2027, 1, 26, tzinfo=ET))
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / name
            s.init_snapshot(d, name, meeting)
            fri, sat = item("fri", "speech", "2027-01-15"), item("sat", "speech", "2027-01-16")
            fri["retrieved_at"] = sat["retrieved_at"] = "2027-01-25T09:00:00-05:00"
            s.add_item(d, meeting, fri, b"in")
            with self.assertRaises(s.SnapshotError):
                s.add_item(d, meeting, sat, b"out")
            self.assertEqual(s.validate(d, meeting), [])

    def test_variant_and_duplicate_and_bad_input(self):
        name = s.add_meeting("2027-03-16", "2027-03-17", sep=True, variant="rehearsal",
                             data_cutoff="blackout", path=self.meetings_file)
        self.assertEqual(name, "2027-03-17-rehearsal")
        with self.assertRaises(s.SnapshotError):
            s.add_meeting("2027-03-16", "2027-03-17", sep=True, variant="rehearsal", path=self.meetings_file)
        with self.assertRaises(s.SnapshotError):
            s.add_meeting("2027-03-16", "2027-03-30", sep=True, path=self.meetings_file)
        with self.assertRaises(s.SnapshotError):
            s.add_meeting("2027-03-16", "2027-03-17", sep=True, variant="Bad Name", path=self.meetings_file)

    def test_no_meeting_date_hardcoded_in_scripts(self):
        """Scripts must take meetings as input; meeting dates live only in data/meetings.json."""
        scripts = Path(__file__).resolve().parent.parent / "scripts"
        pattern = __import__("re").compile(r"20\d\d-\d\d-\d\d")
        for f in scripts.rglob("*.py"):
            hits = [line for line in f.read_text().splitlines() if pattern.search(line) and "YYYY" not in line]
            self.assertEqual(hits, [], f"{f.name} contains a hardcoded date")


class SnapshotCase(unittest.TestCase):
    name = "2026-12-09-final"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / self.name
        self.meeting = MEETINGS[self.name]
        s.init_snapshot(self.dir, self.name, self.meeting)

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, it, content=b"text"):
        """Write an item directly, bypassing add_item's checks, to test the validator."""
        (self.dir / it["path"]).parent.mkdir(parents=True, exist_ok=True)
        (self.dir / it["path"]).write_bytes(content)
        m = s.read_manifest(self.dir)
        m["items"].append(it)
        s.write_manifest(self.dir, m)


class ValidateTests(SnapshotCase):
    def test_empty_snapshot_is_valid(self):
        self.assertEqual(s.validate(self.dir, self.meeting), [])

    def test_items_before_cutoffs_pass(self):
        self.put(item("speech-nov27", "speech", "2026-11-27"))
        self.put(item("jobs-dec4", "economic_data", "2026-12-04T08:30:00-05:00"))
        self.assertEqual(s.validate(self.dir, self.meeting), [])

    def test_deliberately_late_speech_is_rejected_and_named(self):
        self.put(item("speech-nov27", "speech", "2026-11-27"))
        self.put(item("LATE-speech-nov28", "speech", "2026-11-28T10:00:00-05:00"))
        errors = s.validate(self.dir, self.meeting)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("LATE-speech-nov28", errors[0])
        self.assertIn("fed_communication cutoff", errors[0])

    def test_exact_cutoff_boundary(self):
        self.put(item("last-second", "speech", "2026-11-27T23:59:59-05:00"))
        self.assertEqual(s.validate(self.dir, self.meeting), [])
        self.put(item("at-midnight", "speech", "2026-11-28T00:00:00-05:00"))
        errors = s.validate(self.dir, self.meeting)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("at-midnight", errors[0])

    def test_date_only_on_cutoff_day_is_rejected(self):
        self.put(item("speech-nov28", "speech", "2026-11-28"))
        self.assertEqual(len(s.validate(self.dir, self.meeting)), 1)

    def test_data_released_on_meeting_day_is_rejected(self):
        self.put(item("data-dec8", "economic_data", "2026-12-08T08:30:00-05:00"))
        self.assertEqual(len(s.validate(self.dir, self.meeting)), 1)

    def test_naive_datetime_unknown_type_and_bad_url_rejected(self):
        self.put(item("naive", "speech", "2026-11-01T10:00:00"))
        self.put(item("odd", "tweet", "2026-11-01"))
        bad = item("badurl", "speech", "2026-11-01")
        bad["source_url"] = "file:///etc/passwd"
        self.put(bad)
        errors = s.validate(self.dir, self.meeting)
        self.assertEqual(len(errors), 3, errors)

    def test_unlisted_missing_duplicate_and_escaping_files_rejected(self):
        (self.dir / "items" / "sneaky.txt").write_text("not in manifest")
        it = item("missing", "speech", "2026-11-01")
        m = s.read_manifest(self.dir)
        m["items"].append(it)  # no file written
        s.write_manifest(self.dir, m)
        self.put(item("dup", "speech", "2026-11-01", "items/a.txt"))
        self.put(item("dup", "speech", "2026-11-02", "items/b.txt"))
        m = s.read_manifest(self.dir)
        m["items"].append(item("escape", "speech", "2026-11-01", "../outside.txt"))
        s.write_manifest(self.dir, m)
        errors = "\n".join(s.validate(self.dir, self.meeting))
        for expected in ("sneaky.txt", "file not found: items/missing.txt", "duplicate id 'dup'", "inside the snapshot folder"):
            self.assertIn(expected, errors)

    def test_tampered_cutoff_in_manifest_detected(self):
        m = s.read_manifest(self.dir)
        m["cutoffs"]["fed_communication"] = "2026-12-01T00:00:00-05:00"
        s.write_manifest(self.dir, m)
        self.assertTrue(any("cutoff" in e for e in s.validate(self.dir, self.meeting)))


class EarlyVariantTests(SnapshotCase):
    name = "2026-12-09-early"

    def test_december_jobs_report_excluded_from_early_snapshot(self):
        self.put(item("jobs-dec4", "economic_data", "2026-12-04T08:30:00-05:00"))
        errors = s.validate(self.dir, self.meeting)
        self.assertEqual(len(errors), 1)
        self.assertIn("data cutoff", errors[0])


class AddItemTests(SnapshotCase):
    def test_add_item_writes_and_refuses_late_items(self):
        s.add_item(self.dir, self.meeting, item("ok", "speech", "2026-11-20"), b"hello")
        self.assertEqual(s.validate(self.dir, self.meeting), [])
        with self.assertRaises(s.SnapshotError):
            s.add_item(self.dir, self.meeting, item("late", "speech", "2026-11-30"), b"x")
        with self.assertRaises(s.SnapshotError):
            s.add_item(self.dir, self.meeting, item("ok", "speech", "2026-11-21", "items/other.txt"), b"x")
        self.assertFalse((self.dir / "items" / "late.txt").exists())


class FreezeTests(SnapshotCase):
    def test_freeze_then_one_byte_edit_fails_verify(self):
        s.add_item(self.dir, self.meeting, item("a", "speech", "2026-11-20"), b"original text")
        s.freeze(self.dir, self.meeting)
        self.assertEqual(s.verify(self.dir, self.meeting), [])
        (self.dir / "items" / "a.txt").write_bytes(b"original texT")
        errors = s.verify(self.dir, self.meeting)
        self.assertTrue(any("hash mismatch" in e for e in errors), errors)

    def test_added_file_after_freeze_fails_verify(self):
        s.freeze(self.dir, self.meeting)
        (self.dir / "items" / "extra.txt").write_text("added later")
        self.assertTrue(any("hash mismatch" in e for e in s.verify(self.dir, self.meeting)))

    def test_cannot_refreeze_add_to_frozen_or_freeze_invalid(self):
        s.freeze(self.dir, self.meeting)
        with self.assertRaises(s.SnapshotError):
            s.freeze(self.dir, self.meeting)
        with self.assertRaises(s.SnapshotError):
            s.add_item(self.dir, self.meeting, item("b", "speech", "2026-11-20"), b"x")

    def test_invalid_snapshot_cannot_be_frozen(self):
        self.put(item("late", "speech", "2026-11-29"))
        with self.assertRaises(s.SnapshotError):
            s.freeze(self.dir, self.meeting)
        self.assertFalse((self.dir / s.FROZEN).exists())

    def test_unfrozen_snapshot_fails_verify(self):
        self.assertEqual(s.verify(self.dir, self.meeting), [f"{self.name} is not frozen"])


if __name__ == "__main__":
    unittest.main()
