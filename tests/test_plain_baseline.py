"""Plain-model baseline (D50, #26): same inputs, one call, no committee; scored like the committee.

Run: python3 -m unittest discover -s tests -v
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import plain_baseline as pb  # noqa: E402
import runner  # noqa: E402
import snapshot as snap  # noqa: E402

OCT = "2026-10-28"  # a scored past meeting: its outcome and statement are in later snapshots


def prediction(snapshot, key_votes_no=(), decision=("hold", 0)):
    voters = runner.roster(snapshot)["voters"]
    act, bp = decision
    key = "hold" if bp == 0 else f"{act}_{bp}"
    members = {}
    for v in voters:
        rule = {k: ("no" if (v in key_votes_no and k == key) else "yes") for k in pb.PROPOSALS}
        members[v] = {"voting_rule": rule, "dissent_likelihood": {k: (90 if rule[k] == "no" else 5) for k in pb.PROPOSALS}}
    return {"snapshot": snapshot, "decision": {"action": act, "change_bp": bp},
            "vote": {"for": len(voters) - len(key_votes_no), "against": len(key_votes_no)},
            "dissents": [{"name": n, "type": "rate", "lean": "hawkish"} for n in key_votes_no],
            "members": members, "reasoning": "test", "citations": [], "label": pb.LABEL}


def actual_statement(end):
    for d in sorted(snap.SNAPSHOTS_DIR.iterdir()):
        f = d / "items" / "fed_records" / f"statement-{end}.md"
        if f.exists():
            return f.read_text()


class PlainBaselineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, pred, statement=None):
        (self.out / "prediction.json").write_text(json.dumps(pred))
        (self.out / "statement.md").write_text(statement or actual_statement(OCT))

    def test_prepare_refuses_an_unfrozen_snapshot(self):
        with mock.patch.object(runner, "verify", side_effect=SystemExit("not frozen")) as v:
            with self.assertRaises(SystemExit):
                pb.prepare(OCT, self.out)
        self.assertEqual(v.call_args.kwargs.get("allow_unfrozen"), False)
        self.assertFalse((self.out / "packet.md").exists())

    def test_packet_has_every_voter_and_the_briefing_but_no_member_skills(self):
        text = pb.build_packet(OCT)
        for v in runner.roster(OCT)["voters"]:
            self.assertIn(f"## Evidence for {v}", text)
        self.assertIn("Previous statement", text)
        self.assertNotIn("RUN PACKET", text)  # a member's packet carries its skill; this one carries none
        self.assertIn("lines long. Read all of it", text)

    def test_a_good_output_passes_and_malformed_ones_fail(self):
        self.write(prediction(OCT, ["Lisa D. Cook", "Beth M. Hammack"]))
        self.assertEqual(pb.problems(OCT, self.out), [])
        bad = prediction(OCT, ["Lisa D. Cook"])
        bad["vote"] = {"for": 12, "against": 0}
        self.write(bad)
        self.assertTrue(any("add up" in p or "don't match" in p for p in pb.problems(OCT, self.out)))
        missing = prediction(OCT)
        missing["members"].pop("Kevin Warsh")
        self.write(missing)
        self.assertTrue(any("exactly the voters" in p for p in pb.problems(OCT, self.out)))

    def test_score_uses_the_actual_outcome_and_the_same_statement_scorer(self):
        self.write(prediction(OCT, ["Lisa D. Cook", "Beth M. Hammack"]))
        r = pb.score(OCT, self.out)
        self.assertTrue(r["decision"]["right"])
        self.assertEqual(r["votes"]["members_right_on_actual_proposal"], "12 of 12")
        self.assertEqual(r["dissent_types"]["rate"]["voter_and_lean"]["recall"], 1.0)
        self.assertEqual(r["statement"]["word_similarity"], 1.0)
        self.write(prediction(OCT, decision=("raise", 25)))
        r = pb.score(OCT, self.out)
        self.assertFalse(r["decision"]["right"])
        self.assertIn("Plain-model baseline", pb.markdown(r))


if __name__ == "__main__":
    unittest.main()
