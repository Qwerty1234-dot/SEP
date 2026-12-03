"""
Experiment 13 - Unit tests for calculator.py using SPECIAL VALUE TESTING

Special values are inputs that experience says are likely to break a program:
  * Zero              - division by zero, multiplying by zero, 0 to a power
  * Negative numbers  - sign rules, square root of a negative
  * Large values      - very big integers, float overflow, very small results
  * Decimals          - floating-point precision (0.1 + 0.2)
  * Invalid input     - text or None instead of a number

Run from this folder with:
    python3 -m unittest -v test_calculator

Each docstring is:  Test ID | Category | Input | Expected output
"""
import math
import unittest

from calculator import add, subtract, multiply, divide, modulus, power, square_root


class TestZero(unittest.TestCase):
    """Special value: ZERO"""

    def test_01_add_zero_zero(self):
        """TC01 | Zero | add(0, 0) | 0"""
        self.assertEqual(add(0, 0), 0)

    def test_02_add_number_zero(self):
        """TC02 | Zero | add(7, 0) | 7"""
        self.assertEqual(add(7, 0), 7)

    def test_03_subtract_from_zero(self):
        """TC03 | Zero | subtract(0, 5) | -5"""
        self.assertEqual(subtract(0, 5), -5)

    def test_04_multiply_by_zero(self):
        """TC04 | Zero | multiply(12345, 0) | 0"""
        self.assertEqual(multiply(12345, 0), 0)

    def test_05_divide_zero_by_number(self):
        """TC05 | Zero | divide(0, 5) | 0.0"""
        self.assertEqual(divide(0, 5), 0.0)

    def test_06_divide_by_zero(self):
        """TC06 | Zero | divide(10, 0) | ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_07_modulus_by_zero(self):
        """TC07 | Zero | modulus(10, 0) | ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            modulus(10, 0)

    def test_08_power_zero(self):
        """TC08 | Zero | power(5, 0) | 1"""
        self.assertEqual(power(5, 0), 1)

    def test_09_zero_to_negative_power(self):
        """TC09 | Zero | power(0, -1) | ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            power(0, -1)

    def test_10_sqrt_zero(self):
        """TC10 | Zero | square_root(0) | 0.0"""
        self.assertEqual(square_root(0), 0.0)


class TestNegative(unittest.TestCase):
    """Special value: NEGATIVE NUMBERS"""

    def test_11_add_two_negatives(self):
        """TC11 | Negative | add(-5, -3) | -8"""
        self.assertEqual(add(-5, -3), -8)

    def test_12_add_negative_positive(self):
        """TC12 | Negative | add(-5, 8) | 3"""
        self.assertEqual(add(-5, 8), 3)

    def test_13_subtract_negatives(self):
        """TC13 | Negative | subtract(-5, -3) | -2"""
        self.assertEqual(subtract(-5, -3), -2)

    def test_14_multiply_two_negatives(self):
        """TC14 | Negative | multiply(-4, -5) | 20"""
        self.assertEqual(multiply(-4, -5), 20)

    def test_15_multiply_negative_positive(self):
        """TC15 | Negative | multiply(-4, 5) | -20"""
        self.assertEqual(multiply(-4, 5), -20)

    def test_16_divide_negative_by_positive(self):
        """TC16 | Negative | divide(-10, 2) | -5.0"""
        self.assertEqual(divide(-10, 2), -5.0)

    def test_17_divide_two_negatives(self):
        """TC17 | Negative | divide(-10, -2) | 5.0"""
        self.assertEqual(divide(-10, -2), 5.0)

    def test_18_negative_base_odd_power(self):
        """TC18 | Negative | power(-2, 3) | -8"""
        self.assertEqual(power(-2, 3), -8)

    def test_19_negative_exponent(self):
        """TC19 | Negative | power(2, -1) | 0.5"""
        self.assertEqual(power(2, -1), 0.5)

    def test_20_sqrt_negative(self):
        """TC20 | Negative | square_root(-9) | ValueError"""
        with self.assertRaises(ValueError):
            square_root(-9)

    def test_21_modulus_negative(self):
        """TC21 | Negative | modulus(-7, 3) | 2"""
        # Python's % follows the sign of the divisor: -7 % 3 == 2
        self.assertEqual(modulus(-7, 3), 2)


class TestLargeValues(unittest.TestCase):
    """Special value: VERY LARGE (and very small) VALUES"""

    def test_22_add_large_integers(self):
        """TC22 | Large | add(10**18, 10**18) | 2000000000000000000"""
        self.assertEqual(add(10**18, 10**18), 2 * 10**18)

    def test_23_multiply_large_integers(self):
        """TC23 | Large | multiply(10**10, 10**10) | 100000000000000000000"""
        self.assertEqual(multiply(10**10, 10**10), 10**20)

    def test_24_large_power(self):
        """TC24 | Large | power(2, 100) | 1267650600228229401496703205376"""
        self.assertEqual(power(2, 100), 1267650600228229401496703205376)

    def test_25_float_overflow_multiply(self):
        """TC25 | Large | multiply(1e308, 10) | inf"""
        self.assertTrue(math.isinf(multiply(1e308, 10)))

    def test_26_float_overflow_power(self):
        """TC26 | Large | power(10.0, 400) | OverflowError"""
        with self.assertRaises(OverflowError):
            power(10.0, 400)

    def test_27_very_small_result(self):
        """TC27 | Large | divide(1, 10**18) | 1e-18"""
        self.assertAlmostEqual(divide(1, 10**18), 1e-18, places=30)

    def test_28_sqrt_large(self):
        """TC28 | Large | square_root(10**16) | 100000000.0"""
        self.assertEqual(square_root(10**16), 1e8)


class TestDecimals(unittest.TestCase):
    """Special value: DECIMALS (floating-point precision)"""

    def test_29_add_decimals(self):
        """TC29 | Decimal | add(0.1, 0.2) | 0.3 (approx.)"""
        # 0.1 + 0.2 is 0.30000000000000004 in binary floating point
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=9)

    def test_30_recurring_decimal(self):
        """TC30 | Decimal | divide(1, 3) | 0.3333333333 (approx.)"""
        self.assertAlmostEqual(divide(1, 3), 0.3333333333, places=9)


class TestInvalidInput(unittest.TestCase):
    """Special value: INVALID (non-numeric) INPUT"""

    def test_31_text_input(self):
        """TC31 | Invalid | add("5", 3) | TypeError"""
        with self.assertRaises(TypeError):
            add("5", 3)

    def test_32_none_input(self):
        """TC32 | Invalid | divide(None, 2) | TypeError"""
        with self.assertRaises(TypeError):
            divide(None, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
