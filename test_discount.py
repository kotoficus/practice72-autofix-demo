import unittest
from discount import apply_discount


class DiscountTests(unittest.TestCase):
    def test_percentage(self):
        self.assertAlmostEqual(apply_discount(200, 10), 180)
        self.assertAlmostEqual(apply_discount(500, 20), 400)

    def test_zero_discount(self):
        self.assertAlmostEqual(apply_discount(200, 0), 200)

    def test_full_discount(self):
        self.assertAlmostEqual(apply_discount(200, 100), 0)

    def test_fractional_discount(self):
        self.assertAlmostEqual(apply_discount(123.45, 12.5), 108.01875)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            apply_discount(-1, 10)
        with self.assertRaises(ValueError):
            apply_discount(200, 101)


if __name__ == "__main__":
    unittest.main()
