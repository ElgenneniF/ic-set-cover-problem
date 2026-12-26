import unittest

from setcover.orlibrary import parse_orlibrary_text
from setcover.solution import exhaustive


class OrLibraryTests(unittest.TestCase):
    def test_parse_valid_beasley_format(self):
        sample = """
        3 4
        10 5 8 12
        2 1 2
        2 2 3
        3 1 3 4
        """
        rec = parse_orlibrary_text(sample, name="sample-scp")
        self.assertEqual(rec["m"], 3)
        self.assertEqual(rec["n"], 4)
        self.assertEqual(rec["costs"], [10, 5, 8, 12])
        self.assertEqual(rec["matrix"], [
            [1, 1, 0, 0],
            [0, 1, 1, 0],
            [1, 0, 1, 1],
        ])
        self.assertEqual(exhaustive(rec["matrix"], rec["costs"])["objective"], 13)

    def test_reject_malformed_orlibrary(self):
        for bad in ("", "3 4\n10 5", "2 2\n1 1\n1 3\n1 1", "2 2\n1 1\n1 1\n1 2\n99"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_orlibrary_text(bad)
