import unittest

from average import average


class AverageTests(unittest.TestCase):
    def test_keeps_fraction(self):
        self.assertEqual(average([1, 2]), 1.5)

    def test_whole_result(self):
        self.assertEqual(average([2, 4]), 3)

    def test_four_values(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_single_value(self):
        self.assertEqual(average([5]), 5)

    def test_negative_and_positive(self):
        self.assertEqual(average([-1, 1]), 0)


if __name__ == "__main__":
    unittest.main()
