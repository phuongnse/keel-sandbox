import unittest

from parity import is_even


class ParityTests(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(4))
        self.assertTrue(is_even(-2))
        self.assertFalse(is_even(3))
        self.assertFalse(is_even(-5))


if __name__ == "__main__":
    unittest.main()
