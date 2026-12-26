import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from analyze_results import analyze  # noqa: E402


class AnalysisTests(unittest.TestCase):
    def test_analyze_generates_tables_contrasts_and_profile(self):
        rows = []
        for backend, mult in (("scip", 1.0), ("cpsat", 1.5)):
            for d in (0.10, 0.20):
                for rho in (0.0, 0.5):
                    for rep in (1, 2):
                        tp = (2.0 + 10.0 * d + 4.0 * rho + 0.5 * rep) * mult
                        tg = 0.5 * tp
                        rows.append({
                            "index": len(rows) + 1,
                            "cell_id": f"100x400__d{d:.2f}__rho{rho}__cost-unit",
                            "size": "100x400",
                            "density": d,
                            "rho": rho,
                            "cost_regime": "unit",
                            "replicate": rep,
                            "backend": backend,
                            "status": "optimal",
                            "U_final": 10,
                            "L_final": 10,
                            "T_G_wall": tg,
                            "T_P_wall": tp,
                            "solve_wall_s": tp,
                            "run_dir": "dummy",
                        })

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            csv_path = out / "campaign_summary.csv"
            with csv_path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
                writer.writeheader()
                writer.writerows(rows)

            summary = analyze(out, tau=120.0, n_boot=50, seed=42)
            self.assertEqual(summary["total_runs"], 16)
            self.assertEqual(summary["cells"], 8)
            self.assertEqual(summary["contrasts"], 2)
            for fname in ("cell_summary.csv", "contrasts_h1r_h2r.csv", "paired_scip_vs_cpsat.csv",
                          "performance_profile.csv", "analysis_report.md"):
                self.assertTrue((out / "analysis" / fname).is_file())
