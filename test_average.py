import unittest

from average import average


class AverageTests(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([1, 2]), 1.5)


if __name__ == "__main__":
    unittest.main()
