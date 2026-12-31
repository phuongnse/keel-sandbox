import unittest

from parity import is_even


class ParityTests(unittest.TestCase):
    def test_is_even(self):
        for a in (0, 2, -4):
            self.assertTrue(is_even(a), a)
        for a in (1, 7, -3):
            self.assertFalse(is_even(a), a)


if __name__ == "__main__":
    unittest.main()
