import unittest

from backwards import backwards


class BackwardsTests(unittest.TestCase):
    def test_reverses_letters(self):
        self.assertEqual(backwards("abc"), "cba")

    def test_empty_text_stays_empty(self):
        self.assertEqual(backwards(""), "")

    def test_reverses_spaces_and_words_as_characters(self):
        self.assertEqual(backwards("hello world"), "dlrow olleh")


if __name__ == "__main__":
    unittest.main()
