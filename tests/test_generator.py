import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from setcover.generator import describe, fingerprint, generate, validate


CONFIG = {"m": 12, "n": 20, "density": 0.2, "seed": 42, "cost_min": 1, "cost_max": 10}


class GeneratorTests(unittest.TestCase):
    def test_same_seed_and_json_roundtrip(self):
        first, second = generate(CONFIG), generate(CONFIG)
        self.assertEqual(first, second)
        restored = json.loads(json.dumps(first))
        validate(restored)
        self.assertEqual(restored, first)

    def test_coverage_and_density_across_seeds_and_boundaries(self):
        for m, n, density in [(1, 1, 1), (1, 7, 1/7), (5, 4, 0.25),
                              (5, 4, 1), (7, 9, 0.51)]:
            for seed in range(20):
                with self.subTest(m=m, n=n, density=density, seed=seed):
                    record = generate(dict(CONFIG, m=m, n=n, density=density, seed=seed))
                    self.assertTrue(all(any(row[j] for j in record["planted_cover"])
                                        for row in record["matrix"]))
                    realized = sum(map(sum, record["matrix"])) / (m*n)
                    self.assertLessEqual(abs(realized-density), 0.5/(m*n) + 1e-12)

    def test_different_seeds_change_instance(self):
        self.assertNotEqual(generate(CONFIG)["sha256"], generate(dict(CONFIG, seed=43))["sha256"])

    def test_descriptors_against_hand_computed_example(self):
        # Supports: {0}, {0,1}, {1}, {}; six pairs, Jaccard sum = 1.
        stats = describe([[1, 1, 0, 0], [0, 1, 1, 0]], [1, 2, 3, 4])
        self.assertEqual(stats["row_degrees"], [2, 2])
        self.assertEqual(stats["column_degrees"], [1, 2, 1, 0])
        self.assertEqual(stats["empty_columns"], 1)
        self.assertEqual(stats["density"], 0.5)
        self.assertEqual(stats["jaccard_pairs"], 6)
        self.assertAlmostEqual(stats["mean_pairwise_jaccard"], 1/6)
        self.assertIsNone(describe([[1]], [1])["mean_pairwise_jaccard"])

    def test_duplicates_distinguish_costs_and_empty_pairs(self):
        stats = describe([[1, 1, 1, 0, 0]], [2, 2, 3, 1, 1])
        self.assertEqual(stats["duplicate_column_excess"], 3)
        self.assertEqual(stats["equal_cost_duplicate_excess"], 2)
        self.assertEqual(stats["jaccard_pairs"], 9)

    def test_invalid_configurations(self):
        changes = [{"m": 0}, {"n": -1}, {"n": True}, {"seed": 1.2},
                   {"density": 0}, {"density": float("nan")}, {"density": 1.1},
                   {"cost_min": 0}, {"cost_max": 0}, {"unknown": 1}]
        for change in changes:
            with self.subTest(change=change), self.assertRaises(ValueError):
                generate(dict(CONFIG, **change))

    def test_hash_detects_tampering(self):
        record = generate(CONFIG)
        record["config"]["seed"] += 1
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            validate(record)

    def test_semantic_validation_even_with_recomputed_hash(self):
        for field, replacement in [("planted_cover", []), ("costs", [0]*20),
                                    ("matrix", [[0]*20]*12), ("descriptors", {})]:
            record = copy.deepcopy(generate(CONFIG))
            record[field] = replacement
            record["sha256"] = fingerprint(record)
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(record)

    def test_cli_preserves_existing_output(self):
        root = Path(__file__).resolve().parents[1]
        env = dict(os.environ, PYTHONPATH=str(root / "src"))
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "demo.json"
            command = [sys.executable, "-m", "setcover", "--config",
                       str(root / "experiments/configs/demo.json"), "--output", str(output)]
            first = subprocess.run(command, env=env, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            validate(json.loads(output.read_text(encoding="utf-8")))
            original = output.read_bytes()
            second = subprocess.run(command, env=env, capture_output=True, text=True)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual(output.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
