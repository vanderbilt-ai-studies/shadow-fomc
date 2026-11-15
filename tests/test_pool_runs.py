"""Checks for D35 pooling (scripts/pool_runs.py), on synthetic rounds and the stored September runs.

Run: python3 -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_member_output as cmo  # noqa: E402
import pool_runs  # noqa: E402
import snapshot as snap  # noqa: E402

CHAIR = "Chair A"
PREF = {"hold": {"action": "hold", "change_bp": 0}, "raise_25": {"action": "raise", "change_bp": 25},
        "lower_25": {"action": "lower", "change_bp": 25}, "raise_50": {"action": "raise", "change_bp": 50}}


def member(pref, lik_on=None, derived=False):
    lik = {k: 10 for k in cmo.PROPOSALS}
    for k, v in (lik_on or {}).items():
        lik[k] = v
    return {"pred": {"policy_preference": PREF[pref]}, "rule": {}, "lik": lik, "derived": derived}


def round_(prefs, liks=None):
    """prefs: list of preferred keys; member 0 is the Chair."""
    names = [CHAIR] + [f"M{i}" for i in range(1, len(prefs))]
    return {n: member(p, (liks or {}).get(n)) for n, p in zip(names, prefs)}


class PoolTests(unittest.TestCase):
    def test_pooled_majority_overrides_single_run_tie(self):
        r1 = round_(["raise_25"] * 3 + ["hold"] * 3)          # 3-3 tie in run 1
        r2 = round_(["hold"] * 4 + ["raise_25"] * 2)          # hold 4-2 in run 2 (Chair prefers hold)
        out = pool_runs.pool("x", [r1, r2], CHAIR)
        self.assertEqual(out["pooled_counts"]["hold"], 7)
        self.assertEqual(out["decision"], "hold")
        self.assertEqual(out["how"], "pooled absolute majority")
        self.assertEqual(out["per_run_D33"][0]["D33"], "raise_25")   # single-run D33 still reported

    def test_exact_tie_broken_by_chair(self):
        r1 = round_(["raise_25", "raise_25", "hold", "hold"])
        r2 = round_(["raise_25", "hold", "raise_25", "hold"])
        out = pool_runs.pool("x", [r1, r2], CHAIR)
        self.assertEqual(out["pooled_split"], "4 hold vs 4 raise_25")
        self.assertEqual(out["decision"], "raise_25")
        self.assertIn("Chair", out["how"])

    def split_chair_tie(self):
        # 4 raise_25 vs 4 hold pooled; the Chair prefers raise_25 in run 1 and hold in run 2.
        return [round_(["raise_25", "raise_25", "hold", "hold"]), round_(["hold", "raise_25", "hold", "raise_25"])]

    def test_d36_split_chair_tie_goes_to_market(self):
        market = {"as_of_date": "2026-01-01", "source": "test", "probabilities": {"raise_25": 70.0, "hold": 30.0}}
        out = pool_runs.pool("x", self.split_chair_tie(), CHAIR, market)
        self.assertEqual(out["decision"], "raise_25")
        self.assertIn("D36", out["how"])
        self.assertNotIn("unresolved", out)
        market["probabilities"] = {"raise_25": 20.0, "hold": 80.0}
        self.assertEqual(pool_runs.pool("x", self.split_chair_tie(), CHAIR, market)["decision"], "hold")

    def test_d36_no_market_row_is_no_change(self):
        out = pool_runs.pool("x", self.split_chair_tie(), CHAIR, None)
        self.assertEqual(out["decision"], "hold")
        self.assertIn("no market pricing row", out["how"])
        # Even when hold is not one of the tied options, no pricing means no change.
        r1 = round_(["raise_25", "raise_25", "raise_50", "raise_50"])
        r2 = round_(["raise_50", "raise_25", "raise_50", "raise_25"])
        self.assertEqual(pool_runs.pool("x", [r1, r2], CHAIR, None)["decision"], "hold")

    def test_d36_only_when_chair_split(self):
        # Chair consistently prefers hold: the exact tie goes to the Chair, market pricing is not used.
        market = {"as_of_date": "2026-01-01", "source": "test", "probabilities": {"raise_25": 99.0, "hold": 1.0}}
        r1 = round_(["hold", "raise_25", "raise_25", "hold"])
        r2 = round_(["hold", "raise_25", "raise_25", "hold"])
        out = pool_runs.pool("x", [r1, r2], CHAIR, market)
        self.assertEqual(out["decision"], "hold")
        self.assertIsNone(out["D36"])

    def test_plurality_without_majority(self):
        r1 = round_(["hold", "hold", "raise_25", "lower_25", "lower_25"])
        r2 = round_(["hold", "hold", "raise_25", "lower_25", "raise_25"])
        out = pool_runs.pool("x", [r1, r2], CHAIR)
        self.assertEqual(out["decision"], "hold")
        self.assertIn("plurality", out["how"])

    def test_dissenters_use_mean_likelihood_above_50(self):
        liks1 = {"M1": {"hold": 90}, "M2": {"hold": 60}, "M3": {"hold": 50}}
        liks2 = {"M1": {"hold": 30}, "M2": {"hold": 30}, "M3": {"hold": 52}}
        r1 = round_(["hold"] * 4, liks1)
        r2 = round_(["hold"] * 4, liks2)
        out = pool_runs.pool("x", [r1, r2], CHAIR)
        # M1 mean 60 -> dissenter; M2 mean 45 -> not; M3 mean 51 -> dissenter; exactly 50 would not count.
        self.assertEqual(out["predicted_dissenters"], ["M1", "M3"])
        self.assertEqual(out["predicted_vote"], "2-2")


class StoredSeptemberTests(unittest.TestCase):
    def test_september_stored_plus_fresh(self):
        stored = snap.REPO_ROOT / "results" / "chair" / "2026-09-16" / "run-1" / "runs.json"
        fresh = snap.REPO_ROOT / "results" / "2026-09-16" / "run-1" / "chair" / "runs.json"
        if not (stored.exists() and fresh.exists()):
            self.skipTest("stored September runs not present")
        res = pool_runs.main(["2026-09-16", str(stored), str(fresh)])
        self.assertEqual(res["preferences_pooled"], 24)
        self.assertEqual(res["decision"], "raise_25")
        self.assertEqual(res["predicted_dissenters"], [])


if __name__ == "__main__":
    unittest.main()
