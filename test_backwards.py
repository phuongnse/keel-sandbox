import unittest

from backwards import backwards


class BackwardsTests(unittest.TestCase):
    def test_backwards(self):
        self.assertEqual(backwards("abc"), "cba")
        self.assertEqual(backwards(""), "")


if __name__ == "__main__":
    unittest.main()
