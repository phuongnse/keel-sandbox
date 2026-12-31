import unittest

from minimum import minimum


class MinimumTests(unittest.TestCase):
    def test_minimum_first_smaller(self):
        self.assertEqual(minimum(2, 3), 2)

    def test_minimum_second_smaller(self):
        self.assertEqual(minimum(3, 2), 2)

    def test_minimum_equal(self):
        self.assertEqual(minimum(4, 4), 4)

    def test_minimum_negative(self):
        self.assertEqual(minimum(-1, -5), -5)


if __name__ == "__main__":
    unittest.main()
