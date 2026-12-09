"""Checks for issue #2: parsing Fed statements, minutes, and SEPs (offline, from saved pages).

Fixtures in tests/fixtures/fed/ are public federalreserve.gov pages saved on 2026-11-12 (the Dec 9, 2026
statement on 2026-12-09).
Each one covers a format that broke an earlier version of the parser.
Run: python3 -m unittest discover -s tests -v
"""

import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collect_fed_records as c  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures" / "fed"


def page(name):
    return (FIX / name).read_text()


def dissent_summary(st):
    return [(d["name"], d["preferred_change"]) for d in st["dissents"]]


class StatementTests(unittest.TestCase):
    def test_2026_format_vote_count_and_dissenters(self):
        st = c.parse_statement(page("monetary20260729a.htm"))
        self.assertEqual(st["target_range"], [Fraction(7, 2), Fraction(15, 4)])
        self.assertEqual((st["vote_for"], st["vote_against"]), (9, 3))
        self.assertIsNone(st["voting_for"])  # 2026 statements don't list yes votes
        self.assertEqual(dissent_summary(st), [("Beth M. Hammack", Fraction(1, 4)),
                                               ("Neel Kashkari", Fraction(1, 4)),
                                               ("Lorie K. Logan", Fraction(1, 4))])
        self.assertTrue(st["paragraphs"][0].startswith("The Federal Open Market Committee approved"))
        self.assertTrue(st["paragraphs"][-1].startswith("Voting against"))

    def test_2025_format_semicolon_clauses_and_initials(self):
        st = c.parse_statement(page("monetary20251210a.htm"))
        self.assertEqual(len(st["voting_for"]), 9)
        self.assertEqual(st["voting_for"][0], "Jerome H. Powell")  # ", Chair" stripped
        self.assertEqual(dissent_summary(st), [("Stephen I. Miran", Fraction(-1, 2)),
                                               ("Austan D. Goolsbee", Fraction(0)),
                                               ("Jeffrey R. Schmid", Fraction(0))])

    def test_2025_format_comma_and_clauses(self):
        st = c.parse_statement(page("monetary20251029a.htm"))
        self.assertEqual(dissent_summary(st), [("Stephen I. Miran", Fraction(-1, 2)),
                                               ("Jeffrey R. Schmid", Fraction(0))])
        self.assertEqual(st["vote_against"], 2)

    def test_dissent_on_wording_not_rate(self):
        st = c.parse_statement(page("monetary20260429a.htm"))
        wording = [d for d in st["dissents"] if "easing bias" in d["reason"]]
        self.assertEqual([d["name"] for d in wording], ["Beth M. Hammack", "Neel Kashkari", "Lorie K. Logan"])
        self.assertTrue(all(d["preferred_change"] == 0 for d in wording))
        self.assertEqual(st["vote_against"], len(st["dissents"]))

    def test_unspaced_vote_count(self):
        # Dec 9, 2026 wrote "by a 12-0 vote" without spaces; the parser had read it as no count (#14).
        st = c.parse_statement(page("monetary20261209a.htm"))
        self.assertEqual((st["vote_for"], st["vote_against"]), (12, 0))
        self.assertEqual(st["target_range"], [Fraction(4), Fraction(17, 4)])
        self.assertEqual(st["dissents"], [])

    def test_dissent_count_mismatch_is_an_error(self):
        broken = page("monetary20260729a.htm").replace("9 – 3 vote", "9 – 4 vote")
        with self.assertRaises(c.CollectError):
            c.parse_statement(broken)

    def test_non_statement_page_rejected(self):
        with self.assertRaises(c.CollectError):
            c.parse_statement(page("fomcminutes20260916.htm"))


class MinutesTests(unittest.TestCase):
    def test_unanimous_vote_and_attendance(self):
        m = c.parse_minutes(page("fomcminutes20260916.htm"))
        self.assertEqual(len(m["voters_for"]), 12)
        self.assertEqual(m["voters_against"], [])
        self.assertEqual(m["chair"], "Kevin Warsh")
        self.assertEqual(m["vice_chair"], "John C. Williams")
        self.assertIn("Mary C. Daly", m["alternates"])

    def test_dissenters_with_initials_and_reasons(self):
        m = c.parse_minutes(page("fomcminutes20260729.htm"))
        self.assertEqual(len(m["voters_for"]), 9)
        self.assertEqual(m["voters_against"], ["Beth M. Hammack", "Neel Kashkari", "Lorie K. Logan"])


class SepTests(unittest.TestCase):
    def test_medians_and_dots(self):
        s = c.parse_sep(page("fomcprojtabl20260617.htm"))
        self.assertEqual(s["horizons"], ["2026", "2027", "2028", "Longer run"])
        self.assertEqual(s["variables"]["Federal funds rate"]["median"]["2026"], "3.8")
        self.assertEqual(s["participants_per_horizon"]["2026"], 18)
        self.assertEqual(sum(s["dots"]["2026"].values()), 18)


class SplitterTests(unittest.TestCase):
    def test_shared_reason_and_mixed_joiners(self):
        out = c.split_dissent_clauses(
            "A. B. Smith, who preferred to lower the target range by 1/4 percentage point at this meeting, "
            "and Carl D. Jones and Eve F. Lee, who preferred no change to the target range at this meeting")
        self.assertEqual([n for n, _ in out], [["A. B. Smith"], ["Carl D. Jones", "Eve F. Lee"]])


if __name__ == "__main__":
    unittest.main()
