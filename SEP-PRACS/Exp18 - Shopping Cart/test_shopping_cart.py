"""
Unit tests for shopping_cart.py - one test for each discount slab and delivery rule.
Run:  python3 -m unittest -v test_shopping_cart
"""
import unittest
from shopping_cart import add_item, calc_subtotal, discount_rate, calc_bill


class TestShoppingCart(unittest.TestCase):

    def cart(self, *items):
        c = []
        for name, price, qty in items:
            add_item(c, name, price, qty)
        return c

    def test_01_subtotal(self):
        """Subtotal = sum of price x quantity"""
        self.assertEqual(calc_subtotal(self.cart(("Pen", 20, 3), ("Book", 150, 2))), 360)

    def test_02_no_discount_with_delivery(self):
        """Below 1000: 0% discount; below 500 so Rs 50 delivery"""
        b = calc_bill(self.cart(("Pen", 20, 3), ("Book", 150, 2)))      # 360
        self.assertEqual((b["rate"], b["discount"], b["gst"], b["delivery"], b["total"]), (0.0, 0, 64.8, 50, 474.8))

    def test_03_five_percent(self):
        """1000 to 1999.99: 5% discount, free delivery"""
        b = calc_bill(self.cart(("Headphones", 1200, 1)))
        self.assertEqual((b["rate"], b["discount"], b["after_discount"], b["gst"], b["total"]), (0.05, 60, 1140, 205.2, 1345.2))

    def test_04_ten_percent(self):
        """2000 to 4999.99: 10% discount (worked example in the flowchart)"""
        b = calc_bill(self.cart(("Shirt", 799, 2), ("Shoes", 1499, 1)))  # 3097
        self.assertEqual((b["rate"], b["discount"], b["after_discount"], b["gst"], b["total"]), (0.10, 309.7, 2787.3, 501.71, 3289.01))

    def test_05_fifteen_percent(self):
        """5000 and above: 15% discount"""
        b = calc_bill(self.cart(("Phone", 12000, 1)))
        self.assertEqual((b["rate"], b["discount"], b["total"]), (0.15, 1800, 12036.0))

    def test_06_slab_boundaries(self):
        """Exact slab edges get the higher slab"""
        self.assertEqual([discount_rate(v) for v in (999.99, 1000, 1999.99, 2000, 4999.99, 5000)],
                         [0.0, 0.05, 0.05, 0.10, 0.10, 0.15])

    def test_07_invalid_items(self):
        """Price must be > 0 and quantity a whole number >= 1"""
        for bad in (("Pen", 0, 1), ("Pen", -5, 1), ("Pen", 10, 0), ("Pen", 10, 1.5), ("  ", 10, 1)):
            with self.assertRaises(ValueError):
                add_item([], *bad)

    def test_08_empty_cart(self):
        """Checkout with an empty cart is rejected"""
        with self.assertRaises(ValueError):
            calc_bill([])


if __name__ == "__main__":
    unittest.main(verbosity=2)
