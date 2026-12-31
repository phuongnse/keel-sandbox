import unittest

from parity import is_even, is_odd


class ParityTests(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(4))
        self.assertTrue(is_even(-2))
        self.assertFalse(is_even(3))
        self.assertFalse(is_even(-5))

    def test_is_odd(self):
        self.assertTrue(is_odd(3))
        self.assertTrue(is_odd(-5))
        self.assertFalse(is_odd(0))
        self.assertFalse(is_odd(4))


if __name__ == "__main__":
    unittest.main()
