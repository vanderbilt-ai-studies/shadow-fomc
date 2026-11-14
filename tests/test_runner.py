"""Checks for #8 (statement writer), #9 (runner), and D32 (Chair) on stored outputs (offline).

Run: python3 -m unittest discover -s tests -v
"""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import chair  # noqa: E402
import runner  # noqa: E402
import snapshot as snap  # noqa: E402
import statement  # noqa: E402

ROOT = snap.REPO_ROOT
CHAIR_OCT = ROOT / "results" / "chair" / "2026-10-28" / "run-1"
STMT_SEP = ROOT / "results" / "statement" / "2026-09-16" / "sep-actual"


class StatementTests(unittest.TestCase):
    def setUp(self):
        if not (STMT_SEP / "statement.md").exists():
            self.skipTest("statement test output not present")
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        shutil.copy(STMT_SEP / "statement.md", self.d / "statement.md")
        self.dec = json.loads((STMT_SEP / "decision.json").read_text())

    def tearDown(self):
        self.tmp.cleanup()

    def hard(self, dec):
        return [x for x in statement.check("2026-09-16", dec, self.d) if not x.startswith("INFO")]

    def test_real_output_passes(self):
        self.assertEqual(self.hard(self.dec), [])

    def test_wrong_range_fails(self):
        dec = dict(self.dec, target_range=[4.0, 4.25])
        self.assertTrue(any("target range" in x for x in self.hard(dec)))

    def test_missing_dissenter_fails(self):
        dec = dict(self.dec, vote_for=11, vote_against=1, dissents=[{"name": "Lorie K. Logan", "preferred": "x"}])
        out = self.hard(dec)
        self.assertTrue(any("Logan" in x for x in out) and any("vote" in x for x in out))

    def test_sentences_keep_initials_and_drop_bold_label(self):
        s = statement.sentences("Voting against were Beth M. Hammack and Lorie K. Logan. Done.\n\n**" + statement.LABEL + "**")
        self.assertEqual(s, ["Voting against were Beth M. Hammack and Lorie K. Logan.", "Done."])
        self.assertEqual(statement.fed_rate(3.75), "3-3/4")
        self.assertEqual(statement.fed_rate(4.0), "4")


class ChairCheckTests(unittest.TestCase):
    def setUp(self):
        if not (CHAIR_OCT / "proposal.json").exists():
            self.skipTest("chair outputs not present")
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        shutil.copy(CHAIR_OCT / "proposal.json", self.d / "proposal.json")
        self.runs = CHAIR_OCT / "runs.json"

    def tearDown(self):
        self.tmp.cleanup()

    def edit(self, fn):
        p = json.loads((self.d / "proposal.json").read_text())
        fn(p)
        (self.d / "proposal.json").write_text(json.dumps(p))

    def test_real_output_passes(self):
        self.assertEqual(chair.check("2026-10-28", self.runs, self.d), [])

    def test_vote_that_does_not_add_up_fails(self):
        self.edit(lambda p: p.update(expected_vote={"for": 10, "against": 0}))
        self.assertTrue(any("adds to" in x for x in chair.check("2026-10-28", self.runs, self.d)))

    def test_hold_without_implied_dissenters_fails(self):
        # The October first round implies Hammack and Logan dissent on a hold; omitting them must fail.
        self.edit(lambda p: p.update(proposal_key="hold", expected_vote={"for": 12, "against": 0}, expected_dissenters=[]))
        out = chair.check("2026-10-28", self.runs, self.d)
        self.assertTrue(any("not listed" in x for x in out))

    def test_score_reports_the_october_miss(self):
        r = chair.score("2026-10-28", CHAIR_OCT)
        self.assertFalse(r["proposal_ok"])
        self.assertEqual(r["actual"], "hold")


class SecondCallTests(unittest.TestCase):
    def test_unclear_rule_gets_a_second_call_d29(self):
        if not (CHAIR_OCT / "runs.json").exists():
            self.skipTest("stored outputs not present")
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            for s, folder in json.loads((CHAIR_OCT / "runs.json").read_text()).items():
                (run / "members" / s / "out").mkdir(parents=True)
                shutil.copy(Path(folder) / "prediction.json", run / "members" / s / "out" / "prediction.json")
            (run / "chair" / "out").mkdir(parents=True)
            p = json.loads((CHAIR_OCT / "proposal.json").read_text())
            p.update(proposal_key="hold", proposal={"action": "hold", "change_bp": 0, "target_range": [3.75, 4.0]})
            (run / "chair" / "out" / "proposal.json").write_text(json.dumps(p))
            runner.second("2026-10-28", run)
            log = json.loads((run / "second-calls.json").read_text())
            self.assertEqual(log["second_calls"], ["Neel Kashkari"])  # his October rule was 'unclear' on a hold
            self.assertTrue((run / "members" / "kashkari" / "second" / "packet.md").exists())


if __name__ == "__main__":
    unittest.main()
