"""Checks for issue #4: as-of dates, derived figures, the economic-data checks, and key safety.

Tests that need ALFRED use the local cache written during collection; they skip if it's missing.
Run: python3 -m unittest discover -s tests -v
"""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collect_econ_data as econ  # noqa: E402
import secrets_env  # noqa: E402
import snapshot as snap  # noqa: E402
import verify_snapshot as vs  # noqa: E402
from checks import econ_data as ec  # noqa: E402

ET = snap.ET


class AsOfAndDerivedTests(unittest.TestCase):
    def test_as_of_is_last_day_before_cutoff(self):
        meetings = snap.load_meetings()
        self.assertEqual(econ.as_of_date(snap.compute_cutoffs(meetings["2026-12-09-final"]).data), date(2026, 12, 7))
        self.assertEqual(econ.as_of_date(snap.compute_cutoffs(meetings["2026-12-09-early"]).data), date(2026, 11, 27))
        self.assertEqual(econ.as_of_date(snap.compute_cutoffs(meetings["2026-09-16"]).data), date(2026, 9, 14))

    def test_missing_month_gives_no_value_not_a_wrong_one(self):
        # Oct 2025 CPI was never published (government shutdown). Position-based math compared
        # Aug 2026 with Jul 2025 and overstated 12-month inflation (3.71% vs 3.35%).
        obs = [{"date": f"2025-{m:02d}-01", "value": str(100 + m)} for m in range(1, 13) if m != 10] + \
              [{"date": f"2026-{m:02d}-01", "value": str(112 + m)} for m in range(1, 9)]
        out = {d["date"]: d["value"] for d in econ.derive("pct_change_12", obs)}
        self.assertEqual(out["2026-08-01"], round(100 * (120 / 108 - 1), 2))  # Aug vs Aug, not vs Jul
        self.assertNotIn("2026-10-01", out)
        self.assertEqual(econ.derive("monthly_change", obs)[-1], {"date": "2026-08-01", "value": 1.0})
        self.assertNotIn("2025-11-01", {d["date"] for d in econ.derive("monthly_change", obs)})  # Oct missing

    def test_position_based_derived_value_fails_check(self):
        src = snap.SNAPSHOTS_DIR / "2026-09-16"
        if not (src / "items" / "econ_data").exists():
            self.skipTest("economic data not collected")
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "2026-09-16"
            shutil.copytree(src, d)
            p = d / "items/econ_data/CPIAUCSL.json"
            r = json.loads(p.read_text())
            r["derived"]["values"][-1]["value"] = 3.71  # the old, wrong figure
            p.write_text(json.dumps(r))
            ctx = vs.Context("2026-09-16", d, snap.load_meetings()["2026-09-16"], snap.read_manifest(d))
            self.assertEqual(ec.check_derived(ctx)[0].status, vs.FAIL)

    def test_derived(self):
        months = [{"date": f"2025-{m:02d}-01", "value": str(100 + m)} for m in range(1, 13)] + \
                 [{"date": "2026-01-01", "value": "113.3"}]
        self.assertEqual(econ.derive("pct_change_12", months)[-1], {"date": "2026-01-01", "value": 12.18})
        self.assertEqual(econ.derive("monthly_change", months[:2])[-1]["value"], 1.0)
        q = [{"date": "2026-01-01", "value": "100"}, {"date": "2026-04-01", "value": "101"}]
        self.assertEqual(econ.derive("annualized_qoq", q)[-1]["value"], 4.06)


class BrokenEconSnapshotTests(unittest.TestCase):
    NAME = "2026-09-16"

    def setUp(self):
        src = snap.SNAPSHOTS_DIR / self.NAME
        if not (src / "items" / "econ_data").exists():
            self.skipTest("economic data not collected")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / self.NAME
        shutil.copytree(src, self.dir)

    def tearDown(self):
        self.tmp.cleanup()

    def ctx(self):
        return vs.Context(self.NAME, self.dir, snap.load_meetings()[self.NAME], snap.read_manifest(self.dir))

    def edit(self, sid, fn):
        p = self.dir / f"items/econ_data/{sid}.json"
        r = json.loads(p.read_text())
        fn(r)
        p.write_text(json.dumps(r))

    def test_real_snapshot_passes(self):
        try:
            results = [r for c in ec.CHECKS for r in c(self.ctx())]
        except (econ.EconError, secrets_env.MissingKey) as e:
            self.skipTest(f"ALFRED not reachable: {e}")
        self.assertEqual([r for r in results if r.status == vs.FAIL], [])

    def test_missing_series_fails(self):
        m = snap.read_manifest(self.dir)
        m["items"] = [i for i in m["items"] if i["id"] != "econ:PCEPI"]
        snap.write_manifest(self.dir, m)
        self.assertEqual(ec.check_series_present(self.ctx())[0].status, vs.FAIL)

    def test_future_observation_fails(self):
        self.edit("UNRATE", lambda r: r["observations"].append({"date": "2026-10-01", "value": "4.0"}))
        self.assertEqual(ec.check_dates(self.ctx())[0].status, vs.FAIL)

    def test_wrong_derived_value_fails(self):
        self.edit("CPIAUCSL", lambda r: r["derived"]["values"][-1].update(value=9.99))
        self.assertEqual(ec.check_derived(self.ctx())[0].status, vs.FAIL)

    def test_todays_revised_value_fails_vintage_check(self):
        # Swap in a value that wasn't in effect on the as-of date (as if we had used today's data).
        self.edit("PAYEMS", lambda r: r["latest"].update(value="159068"))
        try:
            result = ec.check_vintage_in_effect(self.ctx())[0]
        except (econ.EconError, secrets_env.MissingKey) as e:
            self.skipTest(f"ALFRED not reachable: {e}")
        self.assertEqual(result.status, vs.FAIL)

    def test_vintage_check_never_uses_cached_history(self):
        """The full revision history changes with every release, so the check must refetch it
        (a Nov 12 cached copy once flagged the correct Nov 25 GDP estimate as a mismatch)."""
        calls = []
        real = econ.fred

        def spy(path, refresh=False, **params):
            calls.append((params.get("realtime_end"), refresh))
            raise econ.EconError("stop after recording the call")
        econ.fred = spy
        try:
            with self.assertRaises(econ.EconError):
                ec.check_vintage_in_effect(self.ctx())
        finally:
            econ.fred = real
        self.assertTrue(calls)
        self.assertTrue(all(refresh for end, refresh in calls if end == "9999-12-31"), calls)


class KeySafetyTests(unittest.TestCase):
    def setUp(self):
        try:
            self.key = secrets_env.fred_api_key()
        except secrets_env.MissingKey:
            self.skipTest("no FRED key on this machine")

    def test_key_not_in_cache(self):
        for f in econ.CACHE.glob("*"):
            self.assertNotIn(self.key, f.read_text(errors="ignore"), f"key found in {f.name}")

    def test_key_not_in_any_tracked_file(self):
        out = subprocess.run(["git", "grep", "-l", "-F", self.key], cwd=snap.REPO_ROOT, capture_output=True, text=True)
        self.assertEqual(out.stdout.strip(), "", "the FRED key appears in a tracked file")


if __name__ == "__main__":
    unittest.main()
