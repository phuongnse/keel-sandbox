"""Letter helpers for the sandbox."""

VOWELS = frozenset("aeiouAEIOU")


def is_vowel(letter: str) -> bool:
    return letter in VOWELS
