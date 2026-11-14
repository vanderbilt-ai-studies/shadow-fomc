"""Checks for issue #5: the member-output checker and the profile builder reject bad inputs.

Run: python3 -m unittest discover -s tests -v
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_member_skills as bms  # noqa: E402
import check_member_output as cmo  # noqa: E402
import snapshot as snap  # noqa: E402

SEP = snap.SNAPSHOTS_DIR / "2026-09-16"
OCT = snap.SNAPSHOTS_DIR / "2026-10-28"


def good_prediction():
    c = ["fed:vote-record-2026-07-29", "econ:PCEPILFE"]
    return {"member": "Beth M. Hammack", "snapshot": "2026-09-16", "mode": "standalone",
            "economy_view": {"summary": "x", "citations": c},
            "policy_preference": {"action": "raise", "change_bp": 25, "target_range": [3.75, 4.0], "citations": c},
            "expected_proposal": {"action": "raise", "change_bp": 25, "target_range": [3.75, 4.0], "citations": c},
            "vote": {"vote": "yes", "citations": c}, "dissent_statement": None,
            "voting_rule": {"lower_50": "no", "lower_25": "no", "hold": "no", "raise_25": "yes", "raise_50": "unclear",
                            "reasons": {"hold": "not restrictive enough"}, "guidance_conditions": None, "citations": c},
            "dissent_likelihood": {"lower_50": 97, "lower_25": 90, "hold": 70, "raise_25": 5, "raise_50": 40},
            "dots": {"2026": 4.125}, "evidence_note": None, "label": cmo.LABEL}


class OutputCheckerTests(unittest.TestCase):
    def setUp(self):
        if not (SEP / "items").exists():
            self.skipTest("snapshots not collected")
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, pred, reasoning=None):
        (self.run / "prediction.json").write_text(json.dumps(pred))
        (self.run / "reasoning.md").write_text(reasoning or f"Inflation is high [econ:PCEPILFE].\n\n{cmo.LABEL}\n")
        return cmo.check(SEP, self.run)

    def test_good_output_passes(self):
        self.assertEqual(self.write(good_prediction())["problems"], [])

    def test_citation_from_a_later_snapshot_fails(self):
        p = good_prediction()
        p["vote"]["citations"] = ["fed:vote-record-2026-09-16"]  # the September outcome: only in October's snapshot
        r = self.write(p)
        self.assertFalse(r["ok"])
        self.assertTrue(any("not in this snapshot" in x for x in r["problems"]))

    def test_made_up_citation_in_reasoning_fails(self):
        r = self.write(good_prediction(), f"Per [speech:hammack:2026-09-10:invented].\n\n{cmo.LABEL}\n")
        self.assertFalse(r["ok"])

    def test_no_vote_without_dissent_fails_and_missing_dots_fail(self):
        p = good_prediction()
        p["vote"]["vote"] = "no"
        p["dots"] = None
        r = self.write(p)
        self.assertTrue(any("dissent statement" in x for x in r["problems"]))
        self.assertTrue(any("dots" in x for x in r["problems"]))

    def test_voting_rule_required_and_consistent_d29(self):
        p = good_prediction()
        del p["voting_rule"]
        self.assertTrue(any("voting_rule missing" in x for x in self.write(p)["problems"]))
        p = good_prediction()
        p["voting_rule"]["raise_25"] = "no"  # contradicts the yes vote on the expected +25 proposal
        self.assertTrue(any("contradicts" in x for x in self.write(p)["problems"]))
        p = good_prediction()
        p["voting_rule"]["hold"] = "maybe"
        self.assertTrue(any("yes/no/unclear" in x for x in self.write(p)["problems"]))

    def test_dissent_likelihood_required_and_consistent_d30(self):
        p = good_prediction()
        del p["dissent_likelihood"]
        self.assertTrue(any("dissent_likelihood missing" in x for x in self.write(p)["problems"]))
        p = good_prediction()
        p["dissent_likelihood"]["hold"] = 20  # rule says 'no' (dissent) on a hold
        self.assertTrue(any("contradicts voting_rule[hold]" in x for x in self.write(p)["problems"]))
        p = good_prediction()
        p["dissent_likelihood"]["raise_25"] = 140
        self.assertTrue(any("0 to 100" in x for x in self.write(p)["problems"]))
        self.assertEqual(cmo.dissent_probability(good_prediction(), "hold"), 0.7)

    def test_vote_on_actual_proposal_d28(self):
        p = good_prediction()
        self.assertEqual(cmo.vote_on(p, "raise_25"), "yes")
        self.assertEqual(cmo.vote_on(p, "hold"), "no")
        self.assertEqual(cmo.vote_on(p, "raise_50"), "unclear")
        self.assertEqual(cmo.proposal_key({"action": "raise", "change_bp": 25}), "raise_25")
        self.assertEqual(cmo.proposal_key({"action": "hold", "change_bp": 0}), "hold")

    def test_uncited_section_and_missing_label_fail(self):
        p = good_prediction()
        p["economy_view"]["citations"] = []
        p["label"] = "Prediction"
        r = self.write(p)
        self.assertTrue(any("economy_view has no citations" in x for x in r["problems"]))
        self.assertTrue(any("label" in x for x in r["problems"]))


class ProfileBuilderTests(unittest.TestCase):
    def setUp(self):
        if not (SEP / "items").exists():
            self.skipTest("snapshots not collected")
        self.tmp = tempfile.TemporaryDirectory()
        self.p = Path(self.tmp.name) / "x.md"

    def tearDown(self):
        self.tmp.cleanup()

    def problems(self, text):
        self.p.write_text("- `profile_version`: 2026-11-12\n" + text)
        return bms.check_profile(self.p, "2026-09-16")

    def test_real_profiles_pass(self):
        for name in ("hammack", "williams"):
            self.assertEqual(bms.check_profile(bms.PROFILES / f"{name}.md", "2026-09-16"), [], name)

    def test_hindsight_evidence_date_fails(self):
        self.assertTrue(self.problems("- `evidence_through`: 2026-10-01\n"))

    def test_citing_the_outcome_fails(self):
        self.assertTrue(self.problems("- `evidence_through`: 2026-07-31\n- voted for the hike [fed:vote-record-2026-09-16]\n"))

    def test_invented_quote_fails(self):
        out = self.problems('- `evidence_through`: 2026-07-31\n- "a quote she never said at all" '
                            '[speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]\n')
        self.assertTrue(any("quote not found" in x for x in out))


if __name__ == "__main__":
    unittest.main()


class DigestQuoteCheckTests(unittest.TestCase):
    """D25: a digest quote that isn't word for word in its cited item must fail."""

    def setUp(self):
        self.folder = snap.REPO_ROOT / "data" / "digests" / "2026-09-16"
        if not (self.folder / "hammack.md").exists():
            self.skipTest("digests not built")
        import verify_snapshot as vs
        from checks import digests
        self.vs, self.dg = vs, digests
        self.original = (self.folder / "hammack.md").read_text()

    def tearDown(self):
        (self.folder / "hammack.md").write_text(self.original)

    def ctx(self):
        return self.vs.Context("2026-09-16", SEP, snap.load_meetings()["2026-09-16"], snap.read_manifest(SEP))

    def test_real_digests_pass(self):
        self.assertEqual(self.dg.check_digest_quotes(self.ctx())[0].status, self.vs.PASS)

    def test_altered_quote_fails(self):
        (self.folder / "hammack.md").write_text(self.original.replace("too high for too long", "too high for a while", 1))
        self.assertEqual(self.dg.check_digest_quotes(self.ctx())[0].status, self.vs.FAIL)

    def test_quote_cited_to_wrong_item_fails(self):
        (self.folder / "hammack.md").write_text(self.original.replace(
            "[speech:hammack:2026-07-31:sp-20260731-statement-regarding-july-fomc-meeting-vote]", "[fed:roster]", 1))
        self.assertEqual(self.dg.check_digest_quotes(self.ctx())[0].status, self.vs.FAIL)


class D27SelectionTests(unittest.TestCase):
    """D27: stance/conclusion sentences rank first; both halves of a conditional are kept."""

    def setUp(self):
        import stance
        self.st = stance

    def test_conditional_kept_whole(self):
        sents = ["Payrolls rose in August and wage growth eased a little over the summer months.",
                 "If this continues in the data due over the next two weeks, I would be inclined to support holding the target for the federal funds rate at its current setting.",
                 "If the incoming data for August show this improvement has been fleeting, then it may be appropriate to raise the policy rate when the FOMC meets on September 15 and 16.",
                 "The housing sector remains soft and construction activity has slowed in recent months."]
        picked = self.st.select(sents, 1)
        self.assertIn(sents[1], picked)
        self.assertIn(sents[2], picked)  # the hike half must not be dropped

    def test_conclusion_outranks_keyword_dense_sentence(self):
        dense = "Inflation, inflation expectations, the policy rate, and the labor market outlook all shape monetary policy risks and the outlook for rates."
        verdict = "Unless I am confident that underlying inflation is moving to 2 percent, we have work to do."
        self.assertGreater(self.st.score(verdict), self.st.score(dense))
        self.assertEqual(self.st.strongest([dense, verdict], 1), [verdict])


class D27CoverageCheckTests(unittest.TestCase):
    def setUp(self):
        self.folder = snap.REPO_ROOT / "data" / "digests" / "2026-09-16"
        if not (self.folder / "waller.md").exists():
            self.skipTest("digests not built")
        import verify_snapshot as vs
        from checks import digests
        self.vs, self.dg = vs, digests
        self.original = (self.folder / "waller.md").read_text()

    def tearDown(self):
        (self.folder / "waller.md").write_text(self.original)

    def ctx(self):
        return self.vs.Context("2026-09-16", SEP, snap.load_meetings()["2026-09-16"], snap.read_manifest(SEP))

    def test_real_digests_cover_stance(self):
        self.assertEqual(self.dg.check_stance_coverage(self.ctx())[0].status, self.vs.PASS)

    def test_dropping_a_key_stance_sentence_fails(self):
        lines = self.original.splitlines()
        key = next(i for i, l in enumerate(lines) if l.startswith("### Key stance")) + 1
        sentence = lines[key].split('"')[1]  # the quoted sentence; remove it everywhere in the digest
        text = "\n".join(l for l in lines if sentence not in l)
        (self.folder / "waller.md").write_text(text)
        self.assertEqual(self.dg.check_stance_coverage(self.ctx())[0].status, self.vs.FAIL)
