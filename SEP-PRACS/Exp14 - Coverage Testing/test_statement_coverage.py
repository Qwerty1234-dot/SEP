"""
Test set 1 - designed for 100% STATEMENT coverage (every line runs at least once).
Run:  coverage run --branch -m unittest -v test_statement_coverage
      coverage report -m
"""
import unittest
from railway_fare import calculate_fare


class StatementCoverageTests(unittest.TestCase):

    def test_TC01_invalid_input(self):
        """TC01: age -1 -> ValueError (runs S1, S2)"""
        with self.assertRaises(ValueError):
            calculate_fare(-1, 100, False)

    def test_TC02_child_tatkal(self):
        """TC02: child, 100 km, Tatkal -> 100*2*0.5 + 100 = 200.0 (runs S3, S4, S5, S8, S9, S10)"""
        self.assertEqual(calculate_fare(8, 100, True), 200.0)

    def test_TC03_senior_tatkal(self):
        """TC03: senior, 100 km, Tatkal -> 100*2*0.6 + 100 = 220.0 (runs S6, S7)"""
        self.assertEqual(calculate_fare(65, 100, True), 220.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
