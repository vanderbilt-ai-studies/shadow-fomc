"""Checks for the E8 model grader's deterministic steps (issue #17).

Run: python3 -m unittest discover -s tests -v
"""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import grade_reasoning as gr  # noqa: E402
import snapshot as snap  # noqa: E402

RUN = snap.REPO_ROOT / "results" / "2026-12-09-early" / "run-1"


class GraderPacketTests(unittest.TestCase):
    def setUp(self):
        if not (RUN / "members").exists():
            self.skipTest("early December run not present")
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name) / "snap" / "run-1"
        self.run.mkdir(parents=True)
        # Only members/ is copied: the grader packet can't include an outcome or score it never had.
        shutil.copytree(RUN / "members", self.run / "members")
        self.gd = gr.prepare(self.run)
        self.key = json.loads((self.gd / "key.json").read_text())

    def tearDown(self):
        self.tmp.cleanup()

    def packets(self):
        return {b["batch"]: (self.gd / f"batch-{b['batch']}" / "packet.md").read_text() for b in self.key["batches"]}

    def test_every_member_claim_is_graded_once(self):
        real = [(c["member"], c["kind"]) for b in self.key["batches"] for c in b["cases"] if not c["decoy"]]
        expected = [(m, k) for m in sorted(gr.members(self.run)) for k in gr.CLAIMS]
        self.assertEqual(sorted(real), sorted(expected))

    def test_each_batch_has_planted_mismatches_and_the_key_stays_out(self):
        for b in self.key["batches"]:
            decoys = [c for c in b["cases"] if c["decoy"]]
            self.assertEqual(len(decoys), gr.DECOYS_PER_BATCH)
            self.assertTrue(all(c["evidence_from"] != c["member"] for c in decoys))
        for text in self.packets().values():
            for word in ("decoy", "planted", "evidence_from", "key.json"):
                self.assertNotIn(word, text.lower())

    def test_planted_cases_carry_only_the_other_members_own_speeches(self):
        # D49 (#24): shared econ:/fed: items could genuinely support part of the claim.
        ms = gr.members(self.run)
        cases = [gr.claim_case(n, ms[n], k) for n in sorted(ms) for k in gr.CLAIMS]
        import random
        for d in gr.decoys(cases, random.Random(7), 4):
            self.assertTrue(d["evidence"])
            self.assertTrue(all(k.startswith("speech:") for k in d["evidence"]), list(d["evidence"]))
            self.assertTrue(all(f"speech:{d['evidence_from']}:" in k for k in d["evidence"]))

    def test_evidence_comes_only_from_the_members_own_packet_and_cited_ids(self):
        ms = gr.members(self.run)
        for name, m in ms.items():
            case = gr.claim_case(name, m, "policy_preference")
            self.assertEqual(set(case["evidence"]), set(m["pred"]["policy_preference"]["citations"]))
            for cid, lines in case["evidence"].items():
                self.assertLessEqual(len(lines), gr.LINES_PER_ID)
                for line in lines:
                    probe = line[:40]
                    stripped = m["packet"].replace(" [" + cid + "]", "")
                    self.assertTrue(probe in m["packet"] or probe in stripped, f"{name} {cid}: evidence line not in the member's packet")

    def test_a_new_prepare_keeps_the_earlier_attempt(self):
        second = gr.prepare(self.run)
        self.assertEqual([p.name for p in gr.attempts(self.run)], ["attempt-1", "attempt-2"])
        self.assertTrue((self.gd / "key.json").exists())
        self.assertEqual(gr.grade_dir(self.run), second)
        self.gd, self.key = second, json.loads((second / "key.json").read_text())

    def test_a_line_the_claim_quotes_is_always_kept(self):
        """Attempt 1 ranked lines by word overlap only and dropped a quoted Williams line (#17)."""
        ms = gr.members(self.run)
        for name, m in ms.items():
            case = gr.claim_case(name, m, "policy_preference")
            for q in gr.QUOTED.findall(case["claim"]):
                if len(q.split()) < 3:
                    continue
                tagged = [line for cid in case["evidence"] for line in m["packet"].splitlines()
                          if "[" + cid + "]" in line and q.lower() in line.lower()]
                if tagged:
                    shown = " ".join(line for v in case["evidence"].values() for line in v).lower()
                    self.assertIn(q.lower(), shown, f"{name}: quoted '{q}' is in a cited line but not shown")

    def write_grades(self, decoy_verdict):
        for b in self.key["batches"]:
            grades = [{"case": c["case"], "verdict": decoy_verdict if c["decoy"] else "supported",
                       "deciding_line": "x", "reason": "y"} for c in b["cases"]]
            (self.gd / f"batch-{b['batch']}" / "out" / "grades.json").write_text(json.dumps({"grades": grades}))

    def test_collect_trusts_only_when_every_planted_mismatch_is_caught(self):
        self.write_grades("unsupported")
        g = gr.collect(self.run)
        self.assertTrue(g["trusted"])
        self.assertEqual(g["members_consistent"], g["members_total"])
        self.write_grades("supported")
        self.assertFalse(gr.collect(self.run)["trusted"])
        self.assertIn("NOT trusted", (self.gd / "grades.md").read_text())

    def test_collect_stops_on_a_missing_case(self):
        self.write_grades("unsupported")
        b = self.key["batches"][0]
        f = self.gd / f"batch-{b['batch']}" / "out" / "grades.json"
        f.write_text(json.dumps({"grades": json.loads(f.read_text())["grades"][1:]}))
        with self.assertRaises(SystemExit):
            gr.collect(self.run)

    def test_sample_is_seeded_not_chosen(self):
        self.assertEqual(gr.sample(self.run), gr.sample(self.run))
        self.assertEqual(len(gr.sample(self.run)), gr.SAMPLE_SIZE)


class AgreementTests(unittest.TestCase):
    def test_agreement_reads_owner_marks_and_skips_blank_ones(self):
        a = gr.attempts(RUN)
        gf = a[-1] / "grades.json" if a else None
        if not gf or not gf.exists():
            self.skipTest("run not graded yet")
        g = json.loads(gf.read_text())
        member, verdict = sorted(g["members"].items())[0]
        rel = gr.rel(RUN)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write(f"| {rel} | {member} | {'yes' if verdict['consistent'] else 'no'} | note |\n"
                    f"| {rel} | zzz | | not marked |\n")
        a = gr.agree(Path(f.name))
        Path(f.name).unlink()
        self.assertEqual((a["n"], a["agree"]), (1, 1))


if __name__ == "__main__":
    unittest.main()
