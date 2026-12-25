import unittest

from parity import is_even


class ParityTests(unittest.TestCase):
    def test_is_even_true(self):
        for a in (0, 4, -2):
            with self.subTest(a=a):
                self.assertTrue(is_even(a))

    def test_is_even_false(self):
        for a in (1, 7, -3):
            with self.subTest(a=a):
                self.assertFalse(is_even(a))


if __name__ == "__main__":
    unittest.main()
