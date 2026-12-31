import unittest

from held import is_vowel


class HeldTests(unittest.TestCase):
    def test_vowels_in_both_cases(self):
        for letter in "aeiouAEIOU":
            with self.subTest(letter=letter):
                self.assertTrue(is_vowel(letter))

    def test_non_vowels(self):
        for text in ["b", "B", "y", "Y", "1", "", "ae"]:
            with self.subTest(text=text):
                self.assertFalse(is_vowel(text))


if __name__ == "__main__":
    unittest.main()
