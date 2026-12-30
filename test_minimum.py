import unittest

from minimum import minimum


class MinimumTests(unittest.TestCase):
    def test_minimum_returns_smaller_of_two(self):
        self.assertEqual(minimum(2, 3), 2)
        self.assertEqual(minimum(3, 2), 2)

    def test_minimum_handles_negative_numbers(self):
        self.assertEqual(minimum(-5, 4), -5)

    def test_minimum_returns_value_when_equal(self):
        self.assertEqual(minimum(7, 7), 7)


if __name__ == "__main__":
    unittest.main()
