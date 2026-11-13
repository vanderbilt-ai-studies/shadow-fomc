"""Checks for issue #3: speech selection (D7, D18-D20) and the speech verification checks.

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
MEETING = date(2026, 12, 8)
ECON = ["Inflation and the labor market shape the economic outlook for monetary policy and interest rates."] * 30
OTHER = ["Bank supervision and regulation, capital requirements and stress tests for community banks."] * 30


def e(day, kind="speech", text=None, title="Remarks"):
    x = cs.entry("Ann B. Lee", title, f"https://example.org/{kind}/{day}", day, kind)
    x["_text"] = ECON if text is None else text
    return x


def fetcher(x):
    return {"title": x["title"], "paragraphs": x["_text"], "retrieved_at": "2026-11-29T00:00:00-05:00"}


def run(entries):
    kept, log, window = cs.select_member("Ann B. Lee", entries, CUTOFF, MEETING, fetcher)
    return [k["published"] for k in kept if k["kind"] != "dissent_statement"], log, window


class SelectionTests(unittest.TestCase):
    def test_six_month_window(self):
        self.assertEqual(cs.months_before(date(2026, 11, 28), 6), date(2026, 5, 28))
        self.assertEqual(cs.months_before(date(2026, 8, 31), 6), date(2026, 2, 28))  # clamped
        self.assertEqual(sc._window_start(date(2026, 8, 31)), date(2026, 2, 28))  # independent version agrees

    def test_cutoff_and_window(self):
        days = ["2026-11-28", "2026-11-27", "2026-10-01", "2026-09-01", "2026-08-01", "2026-05-28", "2026-05-27"]
        kept, _, window = run([e(d) for d in days])
        # Nov 28 is past the cutoff; May 27 is just outside 6 months but is an economy item, so D21 reaches back.
        self.assertEqual(kept, ["2026-11-27", "2026-10-01", "2026-09-01", "2026-08-01", "2026-05-28", "2026-05-27"])
        self.assertTrue(window.startswith("6 months") and "reached back to 12 months for 1" in window)

    def test_video_only_excluded_and_slot_refilled_d18(self):
        days = [f"2026-{m:02d}-15" for m in range(6, 12)] + ["2026-11-20"]
        entries = [e(d) for d in days]
        entries[-1]["_text"] = ["Watch the video of the Q&A."]
        kept, log, _ = run(entries)
        self.assertNotIn("2026-11-20", kept)
        self.assertEqual(len(kept), 6)
        self.assertTrue(any("video-only" in x["reason"] for x in log if x["date"] == "2026-11-20"))

    def test_floor_extends_window_to_12_months_d19(self):
        kept, log, window = run([e("2026-11-01"), e("2026-07-01"), e("2026-02-01"), e("2025-12-01"), e("2025-10-01")])
        self.assertTrue(window.startswith("12 months"))
        self.assertEqual(kept, ["2026-11-01", "2026-07-01", "2026-02-01", "2025-12-01"])  # Oct 2025 is beyond 12 months

    def test_economy_first_and_two_non_economy_slots_d20_d21(self):
        entries = [e(f"2026-11-{d:02d}", text=OTHER) for d in range(1, 12)] + \
                  [e(f"2026-07-{d:02d}") for d in range(1, 4)]
        kept, log, _ = run(entries)
        self.assertEqual(kept[:3], ["2026-07-03", "2026-07-02", "2026-07-01"])
        self.assertEqual(len(kept), 5)  # 3 economy + at most 2 non-economy
        self.assertEqual(sum("non-economy limit" in x["reason"] for x in log), 5)  # 7 open slots, 2 used
        self.assertEqual(sum("over the cap" in x["reason"] for x in log), 4)

    def test_economy_reaches_back_12_months_before_off_topic_d21(self):
        entries = [e(f"2026-10-{d:02d}", text=OTHER) for d in range(1, 11)] + \
                  [e("2026-01-15"), e("2025-12-15"), e("2025-11-15")]  # Nov 15 2025 is beyond 12 months
        kept, log, window = run(entries)
        self.assertEqual(window.split(";")[0], "6 months")
        self.assertIn("reached back", window)
        self.assertEqual(kept[:2], ["2026-01-15", "2025-12-15"])
        self.assertEqual(len(kept), 4)

    def test_dissent_statements_always_kept(self):
        kept, log, _ = cs.select_member("Ann B. Lee", [e(f"2026-10-{d:02d}") for d in range(1, 13)]
                                        + [e("2026-08-01", "dissent_statement", ["I dissented because inflation is too high. " * 20])],
                                        CUTOFF, MEETING, fetcher)
        self.assertEqual(sum(k["kind"] == "dissent_statement" for k in kept), 1)

    def test_topic_classifier(self):
        self.assertEqual(cs.classify_topic("Economic Outlook", ECON)["topic"], "economy")
        self.assertEqual(cs.classify_topic("Supervision", OTHER)["topic"], "other")
        mixed = ECON[:2] + OTHER[:2]  # about half economy terms
        self.assertEqual(cs.classify_topic("Remarks", mixed)["topic"], "unclear")

    def test_kind_detection(self):
        self.assertEqual(cs.kind_from("Statement regarding July FOMC meeting vote", "/sp-x"), "dissent_statement")
        self.assertEqual(cs.kind_from("Why I Dissented", "/article/x", "essay"), "dissent_statement")
        self.assertEqual(cs.kind_from("Three Questions", "/article/x", "essay"), "essay")

    def test_presconf_speaker(self):
        self.assertEqual(cs.presconf_speaker("Transcript of Chairman Warsh’s Press Conference"), "Warsh")
        self.assertEqual(cs.presconf_speaker("Transcript of Chair Powell’s Press Conference"), "Powell")


class BrokenSpeechSnapshotTests(unittest.TestCase):
    NAME = "2026-12-09-final"

    def setUp(self):
        src = snap.SNAPSHOTS_DIR / self.NAME
        if not (src / "items" / "speeches").exists():
            self.skipTest("speeches not collected")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / self.NAME
        shutil.copytree(src, self.dir)
        self.manifest = snap.read_manifest(self.dir)
        log = json.loads((cs.LOG_DIR / f"{self.NAME}-speeches.json").read_text())
        six_month = [m for m, w in log["windows"].items() if w.startswith("6 months")]
        self.speeches = [i for i in self.manifest["items"] if i["id"].startswith("speech:")
                         and i["type"] == "speech" and i["member"] in six_month]

    def tearDown(self):
        self.tmp.cleanup()

    def ctx(self):
        return vs.Context(self.NAME, self.dir, snap.load_meetings()[self.NAME], snap.read_manifest(self.dir))

    def add_copy(self, base, **changes):
        n = len(self.manifest["items"])
        new = {**base, **changes, "id": base["id"] + f":copy{n}", "path": base["path"].replace(".md", f"-copy{n}.md")}
        (self.dir / new["path"]).write_text((self.dir / base["path"]).read_text())
        self.manifest["items"].append(new)
        snap.write_manifest(self.dir, self.manifest)

    def status(self, check, name):
        return {r.check: r.status for r in check(self.ctx())}.get(name)

    def test_real_snapshot_has_no_failures(self):
        results = [r for c in sc.CHECKS if c is not sc.check_dates_on_page for r in c(self.ctx())]
        self.assertEqual([r for r in results if r.status == vs.FAIL], [])

    def test_item_before_window_fails(self):
        self.add_copy(self.speeches[0], published_at="2025-06-01")  # beyond even the 12-month reach-back
        self.assertEqual(sc.check_window_and_cap(self.ctx())[0].status, vs.FAIL)

    def test_eleventh_item_fails(self):
        member = max({i["member"] for i in self.speeches}, key=lambda m: sum(i["member"] == m for i in self.speeches))
        base = next(i for i in self.speeches if i["member"] == member)
        for _ in range(cs.MAX_PER_MEMBER + 1 - sum(i["member"] == member for i in self.speeches)):
            self.add_copy(base)
        self.assertEqual(sc.check_window_and_cap(self.ctx())[0].status, vs.FAIL)

    def test_unnamed_or_video_only_text_fails(self):
        p = self.dir / self.speeches[0]["path"]
        p.write_text("# Title\n\n" + "Remarks with no speaker name. " * 80)
        self.assertEqual(self.status(sc.check_text, "Speeches: each text names its member"), vs.FAIL)
        p.write_text(f"# Title\n\n{self.speeches[0]['member']} spoke briefly.")
        self.assertEqual(self.status(sc.check_text, "Speeches: no video-only items included (D18)"), vs.FAIL)

    def test_unlogged_item_fails(self):
        self.add_copy(self.speeches[0], source_url="https://example.org/never-logged")
        self.assertEqual(self.status(sc.check_logged_exclusions,
                                     "Speeches: every inclusion and exclusion logged with a reason"), vs.FAIL)

    def test_missing_press_conference_fails(self):
        self.manifest["items"] = [i for i in self.manifest["items"] if i["type"] != "press_conference"]
        snap.write_manifest(self.dir, self.manifest)
        self.assertEqual(sc.check_press_conferences(self.ctx())[0].status, vs.FAIL)

    def test_too_many_non_economy_fails(self):
        real = sc._log
        log = json.loads(json.dumps(real(self.ctx())))
        log["log"] += [{"member": "Ann B. Lee", "date": f"2026-11-0{i}", "title": "x", "url": f"u{i}", "type": "speech",
                        "decision": "included", "reason": "rank", "topic": "other"} for i in range(1, 4)]
        sc._log = lambda ctx: log
        try:
            self.assertEqual(sc.check_relevance_ranking(self.ctx())[0].status, vs.FAIL)
        finally:
            sc._log = real

    def test_ranking_violation_fails(self):
        real = sc._log
        log = json.loads(json.dumps(real(self.ctx())))
        log["log"] += [{"member": "Ann B. Lee", "date": "2026-11-01", "title": "x", "url": "u1", "type": "speech",
                        "decision": "included", "reason": "rank 10", "topic": "other"},
                       {"member": "Ann B. Lee", "date": "2026-11-02", "title": "y", "url": "u2", "type": "speech",
                        "decision": "excluded", "reason": "over the cap of 10 (topic economy) — D20", "topic": "economy"}]
        sc._log = lambda ctx: log
        try:
            self.assertEqual(sc.check_relevance_ranking(self.ctx())[0].status, vs.FAIL)
        finally:
            sc._log = real


if __name__ == "__main__":
    unittest.main()


class D24ClassifierTests(unittest.TestCase):
    """D24: 'AI' is not off-topic; talks about labor markets, productivity, wages, or inflation are economy."""

    FIX = Path(__file__).resolve().parent / "fixtures" / "speeches"

    def topic(self, name):
        d = json.loads((self.FIX / f"{name}.json").read_text())
        return cs.classify_topic(d["title"], d["paragraphs"])

    def test_cook_ai_talks_are_economy(self):
        self.assertEqual(self.topic("cook-2026-09-28-ai-and-the-economy")["topic"], "economy")
        self.assertEqual(self.topic("cook-2026-05-27-ai-risks")["topic"], "economy")

    def test_barr_ai_talk_is_economy(self):
        self.assertEqual(self.topic("barr-2026-11-12-inequality-and-ai")["topic"], "economy")

    def test_supervision_talk_stays_other(self):
        self.assertEqual(self.topic("bowman-2026-10-06-supervision")["topic"], "other")

    def test_ai_alone_is_not_off_topic(self):
        r = cs.classify_topic("AI", ["Artificial intelligence and AI tools are changing finance and AI research."] * 5)
        self.assertEqual(r["other_terms"], 0)
