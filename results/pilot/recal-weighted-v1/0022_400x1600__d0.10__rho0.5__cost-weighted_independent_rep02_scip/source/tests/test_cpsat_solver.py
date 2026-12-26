import tempfile
import unittest
from pathlib import Path

from setcover.factorial import generate
from setcover.runner import run
from setcover.solution import exhaustive


class CpSatSolverTests(unittest.TestCase):
    def test_cpsat_and_scip_match_exhaustive_unit_and_weighted(self):
        for cost_mode in ("unit", "weighted_class"):
            cfg = {"m": 6, "n": 8, "k": 3, "rho": 0.5, "seed": 20261217, "cost_mode": cost_mode}
            if cost_mode != "unit":
                cfg.update(cost_min=1, cost_max=50)
            inst = generate(cfg)
            expected = exhaustive(inst["matrix"], inst["costs"])["objective"]

            with self.subTest(cost_mode=cost_mode), tempfile.TemporaryDirectory() as tmp:
                res_scip = run(cfg, Path(tmp) / "scip", mode="engineering", backend="scip")
                res_cpsat = run(cfg, Path(tmp) / "cpsat", mode="engineering", backend="cpsat")

                for res in (res_scip, res_cpsat):
                    self.assertEqual(res["status"], "optimal")
                    self.assertEqual(res["endpoint_clock"], "external_monotonic_perf_counter")
                    self.assertEqual(res["U_final"]["value"], expected)
                    self.assertIsNotNone(res["T_G"]["value"])
                    self.assertIsNotNone(res["T_P"]["value"])
                    self.assertLessEqual(res["T_G"]["value"], res["T_P"]["value"])

    def test_pilot_mode_allows_larger_than_engineering_guard(self):
        cfg = {"m": 15, "n": 24, "k": 3, "rho": 0, "seed": 99}
        with tempfile.TemporaryDirectory() as tmp:
            res = run(cfg, Path(tmp) / "pilot_run", mode="pilot", backend="cpsat", workers=2, time_limit=10.0)
            self.assertEqual(res["status"], "optimal")
            self.assertEqual(res["purpose"], "pilot")
            self.assertEqual(res["backend"], "cpsat")
            self.assertEqual(res["workers"], 2)
            self.assertIsNotNone(res["peak_rss_bytes"]["value"])
            env_text = (Path(tmp) / "pilot_run" / "environment.json").read_text(encoding="utf-8")
            self.assertIn('"workers": 2', env_text)
            self.assertIn('"available_ram_bytes_at_start"', env_text)
