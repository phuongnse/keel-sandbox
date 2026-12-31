import unittest

from held import is_vowel


class HeldTests(unittest.TestCase):
    def test_small_vowels_are_vowels(self):
        for letter in "aeiou":
            self.assertTrue(is_vowel(letter), letter)

    def test_capital_vowels_are_vowels(self):
        for letter in "AEIOU":
            self.assertTrue(is_vowel(letter), letter)

    def test_consonants_and_y_are_not_vowels(self):
        for letter in "bcyz":
            self.assertFalse(is_vowel(letter), letter)

    def test_more_than_one_letter_is_not_a_vowel(self):
        self.assertFalse(is_vowel("ei"))

    def test_empty_text_is_not_a_vowel(self):
        self.assertFalse(is_vowel(""))


if __name__ == "__main__":
    unittest.main()
