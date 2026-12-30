import unittest

from parity import is_even


class ParityTests(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(3))

    def test_zero_is_even(self):
        self.assertTrue(is_even(0))

    def test_negative_numbers(self):
        self.assertTrue(is_even(-2))
        self.assertFalse(is_even(-3))


if __name__ == "__main__":
    unittest.main()
