"""
Test set 2 - designed for 100% BRANCH coverage (every decision goes both True and False).
It keeps the 3 statement tests and adds the 2 missing branches.
Run:  coverage run --branch -m unittest -v test_branch_coverage
      coverage report -m
"""
import unittest
from railway_fare import calculate_fare
from test_statement_coverage import StatementCoverageTests   # TC01-TC03 run again here


class ExtraBranchTests(unittest.TestCase):

    def test_TC04_adult_no_tatkal(self):
        """TC04: adult (30), 100 km, normal booking -> 200.0
        covers B6 (adult: not < 12 and not >= 60) and B8 (is_tatkal False)"""
        self.assertEqual(calculate_fare(30, 100, False), 200.0)

    def test_TC05_zero_distance(self):
        """TC05: distance 0 -> ValueError (second half of the D1 condition)"""
        with self.assertRaises(ValueError):
            calculate_fare(30, 0, False)

    def test_TC06_boundaries(self):
        """TC06: boundary ages 11/12 and 59/60 pick the right concession"""
        self.assertEqual(calculate_fare(11, 50, False), 50.0)    # child
        self.assertEqual(calculate_fare(12, 50, False), 100.0)   # adult
        self.assertEqual(calculate_fare(59, 50, False), 100.0)   # adult
        self.assertEqual(calculate_fare(60, 50, False), 60.0)    # senior


if __name__ == "__main__":
    unittest.main(verbosity=2)
