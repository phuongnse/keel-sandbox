import unittest

from held import square


class HeldTests(unittest.TestCase):
    def test_square(self):
        self.assertEqual(square(3), 9)
        self.assertEqual(square(-4), 16)
        self.assertEqual(square(0), 0)


if __name__ == "__main__":
    unittest.main()
