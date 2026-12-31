import unittest

from minimum import minimum


class MinimumTests(unittest.TestCase):
    def test_minimum(self):
        self.assertEqual(minimum(2, 3), 2)
        self.assertEqual(minimum(3, 2), 2)
        self.assertEqual(minimum(4, 4), 4)


if __name__ == "__main__":
    unittest.main()
