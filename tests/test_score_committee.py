"""Checks for #12: D16 dissent scoring by type, the perfect-score self-check (and that it can fail),
the copy-last hand check, rehearsal refusal, and the headline report.

Run: python3 -m unittest discover -s tests -v
"""

import difflib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_artifact_data as bad  # noqa: E402
import december_report as dr  # noqa: E402
import score_committee as sc  # noqa: E402
import snapshot as snap  # noqa: E402
import statement as stmt  # noqa: E402

BACKTESTS = [s for s in ("2026-09-16", "2026-10-28") if sc.smr.actual(snap.load_meetings()[s]["meeting_end"])]


def d(name, t="rate", lean="hawkish"):
    return {"name": name, "type": t, "lean": lean}


class DissentTypeTests(unittest.TestCase):
    def test_rate_and_guidance_scored_separately(self):
        r = sc.dissent_types([d("A"), d("B", "guidance")], [d("A"), d("C", "guidance")])
        self.assertEqual(r["rate"]["voter_and_lean"]["precision"], 1.0)
        self.assertEqual(r["rate"]["voter_and_lean"]["recall"], 1.0)
        self.assertEqual(r["guidance"]["voter_and_lean"]["precision"], 0.0)
        self.assertEqual(r["guidance"]["voter_and_lean"]["recall"], 0.0)

    def test_wrong_type_or_lean_is_not_a_hit(self):
        r = sc.dissent_types([d("A", "guidance")], [d("A", "rate")])
        self.assertEqual(r["rate"]["voter_and_lean"]["recall"], 0.0)
        r = sc.dissent_types([d("A", lean="dovish")], [d("A")])
        self.assertEqual(r["rate"]["voter_and_lean"]["recall"], 0.0)
        self.assertEqual(r["rate"]["voter_only"]["recall"], 1.0)

    def test_unclassified_excluded_and_listed(self):
        r = sc.dissent_types([{"name": "A", "type": "unclassified", "lean": "hawkish"}], [d("B")])
        self.assertEqual(r["excluded"], [{"side": "predicted", "name": "A", "type": "unclassified", "lean": "hawkish"}])
        self.assertIsNone(r["rate"]["voter_and_lean"]["precision"])

    def test_no_dissents_on_either_side_is_undefined_not_zero(self):
        r = sc.dissent_types([], [])
        self.assertIsNone(r["rate"]["voter_and_lean"]["precision"])
        self.assertIsNone(r["rate"]["voter_and_lean"]["recall"])


class SelfCheckTests(unittest.TestCase):
    def setUp(self):
        if not BACKTESTS:
            self.skipTest("no scored meeting available")

    def test_actual_outcome_scores_perfectly(self):
        for s in BACKTESTS:
            self.assertEqual(sc.self_check(s), [], s)

    def corrupted(self, snapshot, mutate):
        with tempfile.TemporaryDirectory() as tmp:
            run = sc.actual_as_prediction(snapshot, Path(tmp))
            mutate(run)
            return sc.imperfections(sc.score(snapshot, run))

    def test_check_the_check_wrong_decision_fails(self):
        def mut(run):
            c = json.loads((run / "chair" / "out" / "comparison.json").read_text())
            c["D33"]["proposal_key"] = "raise_50"
            (run / "chair" / "out" / "comparison.json").write_text(json.dumps(c))
        self.assertTrue(any("decision" in p for p in self.corrupted(BACKTESTS[0], mut)))

    def test_check_the_check_dropped_dissent_and_edited_statement_fail(self):
        s = "2026-10-28" if "2026-10-28" in BACKTESTS else BACKTESTS[0]

        def mut(run):
            p = json.loads((run / "prediction.json").read_text())
            p["dissents"] = [{"name": "Kevin Warsh", "type": "rate", "lean": "dovish"}]
            (run / "prediction.json").write_text(json.dumps(p))
            f = run / "statement" / "out" / "statement.md"
            f.write_text(f.read_text().replace("Committee", "Commitee", 1))
        probs = self.corrupted(s, mut)
        self.assertTrue(any("dissents not perfect" in p for p in probs), probs)
        self.assertTrue(any("statement similarity" in p for p in probs), probs)

    def test_check_the_check_flipped_member_vote_fails(self):
        def mut(run):
            m = sorted((run / "members").iterdir())[0] / "out" / "prediction.json"
            p = json.loads(m.read_text())
            p["voting_rule"] = {k: ("no" if v == "yes" else "yes") for k, v in p["voting_rule"].items()}
            m.write_text(json.dumps(p))
        self.assertTrue(any("votes" in p for p in self.corrupted(BACKTESTS[0], mut)))


class CopyLastHandCheckTests(unittest.TestCase):
    def test_september_copy_last_matches_hand_check(self):
        if "2026-09-16" not in BACKTESTS:
            self.skipTest("September actual not available")
        _, prev = stmt.previous_statement("2026-09-16")
        act = next((x / "items" / "fed_records" / "statement-2026-09-16.md").read_text() for x in sorted(snap.SNAPSHOTS_DIR.iterdir())
                   if (x / "items" / "fed_records" / "statement-2026-09-16.md").exists())
        old, new = stmt.sentences(prev), stmt.sentences(act)
        changed = [i + 1 for i, x in enumerate(old) if x not in new]
        self.assertEqual((len(old), changed), (9, [1, 2, 4, 5, 7, 9]))  # tests/copy-last-hand-check.md, section 1
        a, b = " ".join(old).split(), " ".join(new).split()
        matched = sum(m.size for m in difflib.SequenceMatcher(None, a, b).get_matching_blocks())
        self.assertEqual((len(a), len(b), matched), (167, 131, 96))  # section 2
        self.assertEqual(round(2 * 96 / 298, 3), 0.644)
        sheet = (snap.REPO_ROOT / "tests" / "copy-last-hand-check.md").read_text()
        rows = [ln.split("|")[1:3] for ln in sheet.split("The 13 matched runs", 1)[1].splitlines()
                if ln.startswith("| ") and ln.split("|")[1].strip().isdigit()]
        blocks = [" ".join(a[m.a:m.a + m.size]) for m in difflib.SequenceMatcher(None, a, b).get_matching_blocks() if m.size]
        self.assertEqual([(int(n), t.strip()) for n, t in rows], [(len(x.split()), x) for x in blocks])  # displayed runs exact
        scored = stmt.score("2026-09-16", snap.REPO_ROOT / "results" / "2026-09-16" / "run-1" / "statement" / "out")
        self.assertEqual(scored["copy_last_baseline_similarity"], 0.644)
        self.assertEqual(scored["fed_changed"], [i - 1 for i in changed])


class DotsLabelTests(unittest.TestCase):
    def test_label_uses_the_seps_participant_count(self):
        sep = sc.actual_sep("2026-09-16")
        if not sep:
            self.skipTest("September SEP not available")
        self.assertEqual(sc.sep_participants(sep), 18)
        self.assertEqual(sc.dots_label(12, sep), "12 voters of 18 participants who submitted projections")

    def test_label_falls_back_without_note_and_without_sep(self):
        self.assertEqual(sc.sep_participants({"participants_per_horizon": {"2026": 17, "2027": 16}}), 17)
        self.assertNotIn("19", sc.dots_label(12, None))


class RehearsalAndReportTests(unittest.TestCase):
    def test_scorer_refuses_rehearsal_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "run.json").write_text(json.dumps({"kind": "rehearsal"}))
            with self.assertRaises(SystemExit):
                sc.score("2026-10-28", Path(tmp))

    def test_headline_report_pending_and_side_by_side(self):
        day = snap.load_meetings()["2026-12-09-early"]["meeting_end"]
        md = dr.report(day, snap.REPO_ROOT / "results")
        self.assertIn("`2026-12-09-early` | `2026-12-09-final`", md)
        self.assertIn("Simulation — not statements by Federal Reserve officials.", md)
        self.assertNotIn("2026-10-28", md.split("## Decision baselines")[0])  # no backtest in the headline table

    def test_report_column_fills_scores_once_actual_exists(self):
        if "2026-10-28" not in BACKTESTS:
            self.skipTest("October actual not available")
        rec = bad.meeting_record("2026-10-28", snap.REPO_ROOT / "results" / "2026-10-28", snap.REPO_ROOT / "results")
        col = dr.variant_column(rec)
        self.assertEqual(col["decision_score"], "✓")
        self.assertNotEqual(col["rate_dissents"], dr.PENDING)
        self.assertEqual(dr.variant_column(None), {"status": "no runs yet"})


if __name__ == "__main__":
    unittest.main()
