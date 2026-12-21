import copy
import json
import unittest
from unittest.mock import patch

from setcover.factorial import check_config, derive_seed, generate, validate
from setcover.generator import fingerprint

CONFIG = {"m": 6, "n": 8, "k": 3, "rho": 0.5, "seed": 20261104}


class FactorialTests(unittest.TestCase):
    def test_seed_roundtrip(self):
        a = generate(CONFIG)
        self.assertEqual(a, generate(CONFIG))
        validate(json.loads(json.dumps(a)))
        self.assertNotEqual(a["sha256"], generate(dict(CONFIG, seed=10))["sha256"])

    def test_exact_factors_across_small_cells(self):
        for rho in (0, 0.5):
            for k in (2, 3):
                for seed in range(10):
                    r = generate(dict(CONFIG, rho=rho, k=k, seed=seed))
                    validate(r)
                    d = r["descriptors"]
                    self.assertEqual(d["nonzeros"], 8*k)
                    self.assertEqual(d["q"], 8 if rho == 0 else 4)
                    self.assertEqual(d["multiplicities"], [1]*8 if rho == 0 else [2]*4)

    def test_infeasible_and_invalid_configs(self):
        for changes in ({"m": 0}, {"n": 7}, {"k": 6}, {"rho": 0.2}, {"rho": True}, {"seed": False}, {"k": 1, "n": 4}):
            with self.subTest(changes=changes):
                r = generate(dict(CONFIG, **changes))
                self.assertEqual(r["status"], "generation_failed")
                self.assertEqual(r["attempts"], [])
                self.assertEqual(r["sha256"], fingerprint(r))

    def test_boundary_full_support(self):
        for n, rho in ((1, 0), (2, 0.5)):
            r = generate(dict(CONFIG, m=1, k=1, n=n, rho=rho))
            validate(r)
            self.assertIsNone(r["descriptors"]["unique_mean_pairwise_jaccard"])

    def test_hand_calculated_all_pairs_of_three_rows(self):
        r = generate(dict(CONFIG, m=3, n=3, k=2, rho=0))
        d = r["descriptors"]
        self.assertEqual(d["row_degrees"], [2, 2, 2])
        self.assertEqual(d["column_degrees"], [2, 2, 2])
        self.assertEqual(d["nonzeros"], 6)
        self.assertAlmostEqual(d["mean_pairwise_jaccard"], 1/3)
        self.assertAlmostEqual(d["unique_mean_pairwise_jaccard"], 1/3)

    def test_duplicate_draws_and_attempt_limit(self):
        # Force identical draws only in this test, not in the real generator.
        with patch("setcover.factorial.random.Random.sample", return_value=[0, 1, 2]):
            r = generate(CONFIG)
        self.assertEqual(r["reason"], "attempt_limit")
        self.assertEqual(len(r["attempts"]), 100)
        self.assertTrue(all(a["draws"] == 400 and a["reason"] == "draw_limit" for a in r["attempts"]))
        self.assertEqual(len(r["attempts"][0]["rejections"]), 399)

    def test_whole_attempt_rejected_for_missing_rows(self):
        import itertools
        draws = itertools.cycle([[0, 1], [0, 2]])
        with patch("setcover.factorial.random.Random.sample", side_effect=lambda *args: next(draws)):
            r = generate(dict(CONFIG, m=4, n=2, k=2, rho=0))
        self.assertEqual(len(r["attempts"]), 100)
        self.assertTrue(all(a["reason"] == "uncovered_rows" and a["missing_rows"] == [3] for a in r["attempts"]))

    def test_semantics_even_with_new_hash(self):
        original = generate(CONFIG)
        for field, value in (("costs", [2]*8), ("representative_cover", []), ("classes", [0]*8),
                             ("descriptors", {}), ("matrix", [[1]*8]*6)):
            r = copy.deepcopy(original)
            r[field] = value
            r["sha256"] = fingerprint(r)
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(r)

    def test_seed_derivation_stable_and_separate(self):
        self.assertEqual(derive_seed(42, "engineering", "6x8", "low", 1), derive_seed(42, "engineering", "6x8", "low", 1))
        self.assertNotEqual(derive_seed(42, "pilot", "6x8", "low", 1), derive_seed(42, "main", "6x8", "low", 1))

    def test_weighted_class_preserves_equal_costs_within_duplicate_classes(self):
        cfg = dict(CONFIG, cost_mode="weighted_class", cost_min=1, cost_max=50)
        r = generate(cfg)
        validate(r)
        self.assertEqual(len(r["costs"]), 8)
        self.assertTrue(all(1 <= c <= 50 for c in r["costs"]))
        by_class = {}
        for j, cls in enumerate(r["classes"]):
            by_class.setdefault(cls, set()).add(r["costs"][j])
        self.assertTrue(all(len(vals) == 1 for vals in by_class.values()))

        tampered = copy.deepcopy(r)
        first_cls = tampered["classes"][0]
        other_j = next(j for j in range(1, 8) if tampered["classes"][j] == first_cls)
        tampered["costs"][other_j] += 1
        tampered["sha256"] = fingerprint(tampered)
        with self.assertRaises(ValueError):
            validate(tampered)

    def test_weighted_independent_allows_distinct_costs(self):
        cfg = dict(CONFIG, cost_mode="weighted_independent", cost_min=5, cost_max=20)
        r = generate(cfg)
        validate(r)
        self.assertTrue(all(5 <= c <= 20 for c in r["costs"]))
