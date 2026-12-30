import unittest

from backwards import backwards


class BackwardsTests(unittest.TestCase):
    def test_reverses_text(self):
        self.assertEqual(backwards("abc"), "cba")

    def test_empty_text(self):
        self.assertEqual(backwards(""), "")

    def test_single_character(self):
        self.assertEqual(backwards("a"), "a")


if __name__ == "__main__":
    unittest.main()
