"""Checks for #11 (market-pricing record and validator, D2, AC10). Test rows are synthetic, written to temp files.

Run: python3 -m unittest discover -s tests -v
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import market_pricing as mp  # noqa: E402

HEADER = ",".join(mp.COLUMNS)
GOOD = [
    "2026-10-28,2026-10-27,hold,80,WIRP,Bloomberg WIRP,2026-10-27,,synthetic",
    "2026-10-28,2026-10-27,raise_25,20,WIRP,Bloomberg WIRP,2026-10-27,,synthetic",
    "2026-09-16,2026-09-15,raise_25,61.5,news_article,Example News: Fed odds,2026-09-15,https://example.com/a,synthetic",
    "2026-09-16,2026-09-15,hold,38.6,news_article,Example News: Fed odds,2026-09-15,https://example.com/a,synthetic",
]


class MarketPricingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.csv = self.root / "market-pricing.csv"

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self, rows, header=HEADER):
        self.csv.write_text("\n".join([header] + rows) + "\n")
        return mp.validate(self.csv, repo_root=self.root)

    def test_repo_template_is_valid(self):
        self.assertEqual(mp.validate(), [])

    def test_good_rows_pass(self):
        self.assertEqual(self.errors(GOOD), [])

    def test_missing_source_fails(self):
        bad = [GOOD[0].replace("Bloomberg WIRP", ""), GOOD[1]]
        self.assertTrue(any("missing source" in e for e in self.errors(bad)))

    def test_missing_as_of_date_fails(self):
        bad = [GOOD[0].replace("2026-10-28,2026-10-27,", "2026-10-28,,", 1), GOOD[1]]
        self.assertTrue(any("missing as_of_date" in e for e in self.errors(bad)))

    def test_missing_source_date_fails(self):
        bad = [GOOD[0].replace("Bloomberg WIRP,2026-10-27", "Bloomberg WIRP,"), GOOD[1]]
        self.assertTrue(any("missing source_date" in e for e in self.errors(bad)))

    def test_sum_not_100_fails(self):
        bad = [GOOD[0], GOOD[1].replace(",20,", ",35,")]
        self.assertTrue(any("sum to 115" in e for e in self.errors(bad)))

    def test_news_article_without_url_fails(self):
        bad = [GOOD[2].replace("https://example.com/a", ""), GOOD[3]]
        self.assertTrue(any("needs source_url" in e for e in self.errors(bad)))

    def test_unknown_meeting_and_outcome_fail(self):
        errs = self.errors(["2026-10-29,2026-10-27,cut,100,WIRP,Bloomberg WIRP,2026-10-27,,"])
        self.assertTrue(any("not a meeting_end" in e for e in errs))
        self.assertTrue(any("outcome 'cut'" in e for e in errs))

    def test_pricing_from_decision_day_fails(self):
        bad = [GOOD[0].replace("2026-10-28,2026-10-27,hold", "2026-10-28,2026-10-28,hold"), GOOD[1]]
        self.assertTrue(any("not before the decision day" in e for e in self.errors(bad)))

    def test_duplicate_outcome_and_wrong_header_fail(self):
        self.assertTrue(any("duplicate" in e for e in self.errors([GOOD[0], GOOD[0].replace(",80,", ",20,")])))
        self.assertTrue(any("header" in e for e in self.errors(GOOD, header="meeting,outcome,probability")))

    def test_bloomberg_export_in_repo_fails(self):
        (self.root / "wirp-oct.png").write_bytes(b"x")
        self.assertTrue(any("Bloomberg" in e for e in self.errors(GOOD)))

    def test_as_of_cutoff_excludes_later_rows(self):
        later = [r.replace("2026-10-27,", "2026-10-26,").replace(",80,", ",60,").replace(",20,", ",40,") for r in GOOD[:2]]
        self.csv.write_text("\n".join([HEADER] + GOOD + later) + "\n")
        self.assertEqual(mp.latest("2026-10-28", self.csv)["as_of_date"], "2026-10-27")
        got = mp.latest("2026-10-28", self.csv, as_of_max=mp.last_data_day("2026-10-28"))  # last data day Oct 26
        self.assertEqual(got["as_of_date"], "2026-10-26")
        self.assertEqual(got["probabilities"]["hold"], 60.0)
        self.assertEqual(got["stale_days"], 0)
        self.assertIsNone(mp.latest("2026-10-28", self.csv, as_of_max=mp.last_data_day("2026-10-28").replace(day=1)))

    def test_latest_picks_most_likely(self):
        self.csv.write_text("\n".join([HEADER] + GOOD) + "\n")
        got = mp.latest("2026-10-28", self.csv)
        self.assertEqual(got["most_likely"], "hold")
        self.assertEqual(got["probabilities"], {"hold": 80.0, "raise_25": 20.0})


if __name__ == "__main__":
    unittest.main()
