"""Checks for #10: the page is data-driven and the generator reads results/ correctly.

Run: python3 -m unittest discover -s tests -v
"""

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_artifact_data as bad  # noqa: E402
import snapshot as snap  # noqa: E402

PAGE = snap.REPO_ROOT / "artifact" / "index.html"


class ArtifactDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = bad.build(snap.REPO_ROOT / "results")

    def test_page_has_no_meeting_data_and_loads_data_js(self):
        html = PAGE.read_text()
        self.assertIn('<script src="data.js"></script>', html)
        self.assertEqual(re.findall(r"20\d\d-\d\d-\d\d", html), [], "page must not hardcode meeting dates")
        self.assertIn("Simulation — not statements by Federal Reserve officials.", html)

    def test_backtests_and_pending_headline(self):
        names = [b["snapshot"] for b in self.data["backtests"]]
        for n in names:
            self.assertEqual(snap.load_meetings()[n]["meeting_end"], n)
        self.assertGreaterEqual(len(names), 1)
        self.assertTrue(all(b["role"] == "backtest" for b in self.data["backtests"]))
        if not self.data["headline"]["runs_by_variant"]:
            self.assertTrue(self.data["headline"]["variant_info"], "pending headline needs its variants' cutoffs")

    def test_every_citation_resolves_to_a_source_url(self):
        for b in self.data["backtests"]:
            self.assertEqual(b["unresolved_citations"], [], b["snapshot"])
            self.assertTrue(all(c["url"] for c in b["citations"].values()), b["snapshot"])

    def test_redline_keeps_paragraphs(self):
        d = bad.word_diff("A b.\n\nC d.", "A x.\n\nC d.")
        self.assertIn(["=", bad.PARA + " C d."], d)
        self.assertIn(["-", "b."], d)
        self.assertIn(["+", "x."], d)

    def test_label_stripped_from_member_text(self):
        self.assertEqual(bad.strip_label("Text.\n\n*Simulation — not statements by Federal Reserve officials.*"), "Text.")


if __name__ == "__main__":
    unittest.main()
