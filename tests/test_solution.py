import unittest

from setcover.solution import exhaustive, greedy, verify


class SolutionTests(unittest.TestCase):
    def test_lexicographic_then_index_tie(self):
        matrix = [[0, 1, 1], [1, 0, 0]]
        result = greedy(matrix, [1]*3)
        self.assertEqual(result["selection_order"], [1, 0])
        self.assertEqual(result["certificate"]["cost"], 2)

    def test_multiple_optima_with_duplicates(self):
        self.assertEqual(exhaustive([[1, 1, 0], [0, 0, 1]], [1]*3),
                         {"objective": 2, "optimal_solutions": 2})

    def test_reject_bad_values_coverage_cost(self):
        for values, cost in (([0.5, 1], None), ([float("nan"), 1], None),
                             ([float("inf"), 1], None), ([0, 0], None), ([1, 0], 2), ([-1, 1], None)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                verify([[1, 1]], [1, 1], values, cost)
        self.assertEqual(verify([[1, 1]], [1, 1], [1-1e-7, 1e-7], 1)["cost"], 1)

    def test_infeasible_and_enumeration_guard(self):
        self.assertIsNone(exhaustive([[0, 0]], [1, 1])["objective"])
        with self.assertRaises(ValueError):
            greedy([[0, 0]], [1, 1])
        with self.assertRaises(ValueError):
            exhaustive([[1]*21], [1]*21)
