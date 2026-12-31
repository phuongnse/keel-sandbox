import unittest

from minimum import minimum


class MinimumTests(unittest.TestCase):
    def test_returns_smaller_when_first_is_smaller(self):
        self.assertEqual(minimum(2, 3), 2)

    def test_returns_smaller_when_second_is_smaller(self):
        self.assertEqual(minimum(3, 2), 2)

    def test_returns_smaller_for_negatives(self):
        self.assertEqual(minimum(-1, -5), -5)

    def test_returns_same_value_when_equal(self):
        self.assertEqual(minimum(4, 4), 4)


if __name__ == "__main__":
    unittest.main()
