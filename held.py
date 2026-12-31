"""Letter helpers."""


def is_vowel(letter: str) -> bool:
    return len(letter) == 1 and letter.lower() in "aeiou"
