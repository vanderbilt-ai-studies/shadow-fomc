"""Profile-wording check (#32, member rule 7): it must catch the December Warsh failure and pass a labeled or sourced phrase."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_profile_wording as cpw  # noqa: E402

PACKET = """# RUN PACKET
## Profile
- His stated test: "We must be confident that inflation is moving to our objective, clearly and at sufficient speed." [speech:x:1]
## How to run
rules
# Economic briefing
## Data
Core inflation rose to 3.2 percent [econ:PCE].
# Evidence digest
"Policy should stay restrictive for some time." [speech:x:2]
"""


def run(reasoning, packet=PACKET):
    d = Path(tempfile.mkdtemp())
    (d / "packet.md").write_text(packet)
    out = d / "out"
    out.mkdir()
    (out / "prediction.json").write_text(json.dumps({"label": "Simulation"}))
    (out / "reasoning.md").write_text(reasoning)
    return cpw.check(d / "packet.md", out)


class ProfileWordingTests(unittest.TestCase):
    def test_catches_the_december_warsh_failure(self):
        """Check the check: the stored final-run Warsh outputs the owner marked 'no' must be flagged."""
        for run in sorted(ROOT.glob("results/*-final/run-*/members/warsh")):
            found = cpw.check(run / "packet.md", run / "out")
            flagged = " ".join(p for f in found if not f["labeled"] for p in f["phrases"])
            self.assertIn("clearly and at sufficient speed", flagged, run)

    def test_unlabeled_profile_quote_is_flagged(self):
        found = run("My test is whether inflation is moving to our objective clearly and at sufficient speed [speech:x:2].")
        self.assertTrue(found and not found[0]["labeled"])

    def test_profile_quote_labeled_as_profile_passes(self):
        found = run("Per the profile, the test is whether inflation is moving to our objective clearly and at sufficient speed.")
        self.assertTrue(found and all(f["labeled"] for f in found))

    def test_wording_that_is_in_the_evidence_is_not_flagged(self):
        packet = PACKET.replace("rose to 3.2 percent", "is moving to our objective clearly and at sufficient speed")
        self.assertEqual(run("Inflation is moving to our objective clearly and at sufficient speed [econ:PCE].", packet), [])

    def test_citation_ids_are_ignored(self):
        self.assertEqual(run("Policy should stay restrictive [speech:x:1] [speech:x:2]."), [])


if __name__ == "__main__":
    unittest.main()
