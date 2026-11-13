"""Checks for issue #3: speech selection rules (D7) and the speech verification checks.

Run: python3 -m unittest discover -s tests -v
"""

import json
import shutil
import sys
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collect_speeches as cs  # noqa: E402
import snapshot as snap  # noqa: E402
import verify_snapshot as vs  # noqa: E402
from checks import speeches as sc  # noqa: E402

ET = snap.ET
CUTOFF = datetime(2026, 11, 28, tzinfo=ET)


def e(member, day, kind="speech"):
    return cs.entry(member, f"{kind} {day}", f"https://example.org/{member}/{day}", day, kind)


class SelectionTests(unittest.TestCase):
    def test_six_month_window(self):
        self.assertEqual(cs.months_before(date(2026, 11, 28), 6), date(2026, 5, 28))
        self.assertEqual(cs.months_before(date(2026, 8, 31), 6), date(2026, 2, 28))  # clamped
        self.assertEqual(sc._window_start(date(2026, 8, 31)), date(2026, 2, 28))  # independent version agrees

    def test_window_cutoff_and_dissents(self):
        entries = [e("A", "2026-11-27"), e("A", "2026-11-28"), e("A", "2026-05-28"), e("A", "2026-05-27"),
                   e("A", "2026-07-31", "dissent_statement"), e("A", "2025-11-01", "dissent_statement")]
        chosen = [x["published"] for x in cs.select(entries, CUTOFF, date(2026, 12, 8))["A"]]
        self.assertEqual(chosen, ["2026-11-27", "2026-07-31", "2026-05-28"])  # Nov 28 is past the cutoff

    def test_cap_of_ten_keeps_dissent_statements_and_skips_bad_pages(self):
        days = [f"2026-{m:02d}-{d:02d}" for m in (10, 11) for d in (1, 5, 9, 13, 17, 21)]
        entries = [e("A", x) for x in days] + [e("A", "2026-06-01", "dissent_statement")]
        selected = cs.select(entries, CUTOFF, date(2026, 12, 8))["A"]
        bad = selected[0]["url"]
        kept = cs.limit_with_pages(selected, lambda x: None if x["url"] == bad else {"paragraphs": []})
        self.assertEqual(sum(x["kind"] != "dissent_statement" for x in kept), 10)
        self.assertEqual(sum(x["kind"] == "dissent_statement" for x in kept), 1)
        self.assertNotIn(bad, [x["url"] for x in kept])

    def test_kind_detection(self):
        self.assertEqual(cs.kind_from("Statement regarding July FOMC meeting vote", "/sp-x"), "dissent_statement")
        self.assertEqual(cs.kind_from("Why I Dissented", "/article/x", "essay"), "dissent_statement")
        self.assertEqual(cs.kind_from("Three Questions", "/article/x", "essay"), "essay")


class BrokenSpeechSnapshotTests(unittest.TestCase):
    NAME = "2026-10-28"

    def setUp(self):
        src = snap.SNAPSHOTS_DIR / self.NAME
        if not (src / "items" / "speeches").exists():
            self.skipTest("speeches not collected")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / self.NAME
        shutil.copytree(src, self.dir)
        self.manifest = snap.read_manifest(self.dir)
        self.speeches = [i for i in self.manifest["items"] if i["id"].startswith("speech:") and i["type"] == "speech"]

    def tearDown(self):
        self.tmp.cleanup()

    def ctx(self):
        return vs.Context(self.NAME, self.dir, snap.load_meetings()[self.NAME], snap.read_manifest(self.dir))

    def add_copy(self, base, **changes):
        new = {**base, **changes, "id": base["id"] + f":copy{len(self.manifest['items'])}",
               "path": base["path"].replace(".md", f"-copy{len(self.manifest['items'])}.md")}
        (self.dir / new["path"]).write_text(changes.pop("_text", None) or (self.dir / base["path"]).read_text())
        self.manifest["items"].append(new)
        snap.write_manifest(self.dir, self.manifest)

    def test_real_snapshot_has_no_failures(self):
        results = [r for c in sc.CHECKS if c is not sc.check_dates_on_page for r in c(self.ctx())]
        self.assertEqual([r for r in results if r.status == vs.FAIL], [])

    def test_item_before_window_fails(self):
        self.add_copy(self.speeches[0], published_at="2026-01-05")
        self.assertEqual(sc.check_window_and_cap(self.ctx())[0].status, vs.FAIL)

    def test_eleventh_item_fails(self):
        member = max({i["member"] for i in self.speeches}, key=lambda m: sum(i["member"] == m for i in self.speeches))
        base = next(i for i in self.speeches if i["member"] == member)
        for _ in range(cs.MAX_PER_MEMBER + 1 - sum(i["member"] == member for i in self.speeches)):
            self.add_copy(base)
        self.assertEqual(sc.check_window_and_cap(self.ctx())[0].status, vs.FAIL)

    def test_text_not_naming_member_fails_and_short_text_needs_owner(self):
        base = self.speeches[0]
        p = self.dir / base["path"]
        p.write_text("# Title\n\n" + "Remarks with no speaker name. " * 80)
        statuses = {r.check: r.status for r in sc.check_text(self.ctx())}
        self.assertEqual(statuses["Speeches: each text names its member"], vs.FAIL)
        p.write_text(f"# Title\n\n{base['member']} spoke briefly.")
        statuses = {r.check: r.status for r in sc.check_text(self.ctx())}
        self.assertEqual(statuses["Speeches: text present (not video-only)"], vs.NEEDS_YOU)


if __name__ == "__main__":
    unittest.main()
