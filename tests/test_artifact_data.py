"""Checks for #10: the page is data-driven and the generator reads results/ correctly.

Run: python3 -m unittest discover -s tests -v
"""

import json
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

    def test_summary_renders_from_data_only(self):
        """Every figure, name and verdict in the executive summary comes from data.js; none is written into the page."""
        S = self.data["summary"]
        page = PAGE.read_text()
        self.assertIn("summaryRender()", page)
        html = page.split('<script src="data.js"></script>', 1)[1]  # the page's own code
        self.assertIn("D.summary", html)
        self.assertNotIn("of 24", page)
        values = set()
        for c in S["cards"]:
            values.update(x for x in (c.get("model"), c.get("baseline"), c.get("verdict")) if x and x != "Pending")
        values.update(v for v in re.findall(r"\d+\.\d{2,}|\d{2,}\.\d+", json.dumps(S))
                      if (float(v) * 8) % 1)  # distinctive decimal figures (exact eighths are the page's fraction table)
        values.update(re.findall(r"\d+ of \d+", json.dumps(S["cards"])))           # every "k of n"
        for b in self.data["backtests"]:
            values.update(m["name"].split()[-1] for m in b["runs"][0]["members"])  # member surnames
        values.add(S["key_finding"])
        leaked = sorted(v for v in values if v in html)
        self.assertEqual(leaked, [], "summary content hardcoded in the page")

    def test_summary_repo_facts_are_read_from_the_repo(self):
        R = self.data["summary"]["repo"]
        skills = list((snap.REPO_ROOT / ".claude" / "skills").glob("*/SKILL.md"))
        self.assertEqual(R["skills_total"], len(skills))
        self.assertEqual(R["member_skills"], len([s for s in skills if s.parent.name.startswith("member-")]))
        self.assertEqual(R["decisions"], len(re.findall(r"^\| D\d+ \|", (snap.REPO_ROOT / "SPEC.md").read_text(), re.M)))
        self.assertIsInstance(R["tests"], int)

    def test_summary_cards_headline_first_and_honest(self):
        cards = self.data["summary"]["cards"]
        self.assertEqual(cards[0]["key"], "december")
        if not self.data["headline"]["runs_by_variant"]:
            self.assertEqual(cards[0]["status"], "pending")
        votes = next((c for c in cards if c["key"] == "votes"), None)
        if votes and "stored round: model" in votes["baseline"]:
            m, b = map(int, re.search(r"model (\d+) vs majority (\d+)", votes["baseline"]).groups())
            self.assertEqual("beats the model" in votes["verdict"], b > m)

    def test_december_card_fills_from_headline_runs(self):
        fake = {"meeting_end": "2026-12-09", "runs_by_variant": {"final": {
            "pooled": {"decision": "hold", "pooled_split": "20 hold vs 16 raise_25", "score": {"available": False}}, "mock": True}}}
        card = bad.summary_cards([], fake)[0]
        self.assertEqual((card["status"], card["tone"]), ("ready", "pending"))
        self.assertIn("hold", card["model"])

    def test_label_stripped_from_member_text(self):
        self.assertEqual(bad.strip_label("Text.\n\n*Simulation — not statements by Federal Reserve officials.*"), "Text.")


if __name__ == "__main__":
    unittest.main()
