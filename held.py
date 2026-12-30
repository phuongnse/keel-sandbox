"""Letter helpers."""


VOWELS = {"a", "e", "i", "o", "u"}


def is_vowel(letter: str) -> bool:
    return letter.lower() in VOWELS
