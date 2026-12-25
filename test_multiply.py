import unittest

from multiply import multiply


class MultiplyTests(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(multiply(2, 3), 6)
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(0, 5), 0)


if __name__ == "__main__":
    unittest.main()
