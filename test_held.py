import unittest

from held import is_vowel


class HeldTests(unittest.TestCase):
    def test_is_vowel(self):
        for letter in "aeiouAEIOU":
            with self.subTest(letter=letter):
                self.assertTrue(is_vowel(letter))
        for text in ["b", "y", "", "ae", "xyz"]:
            with self.subTest(text=text):
                self.assertFalse(is_vowel(text))


if __name__ == "__main__":
    unittest.main()
