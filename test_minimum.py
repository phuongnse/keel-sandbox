import unittest

from minimum import minimum


class MinimumTests(unittest.TestCase):
    def test_smaller_first(self):
        self.assertEqual(minimum(2, 3), 2)

    def test_smaller_second(self):
        self.assertEqual(minimum(3, 2), 2)

    def test_negatives(self):
        self.assertEqual(minimum(-1, 1), -1)


if __name__ == "__main__":
    unittest.main()
