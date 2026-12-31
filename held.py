"""Letter checks used to smoke-test Keel."""


def is_vowel(letter: str) -> bool:
    return letter.lower() in ("a", "e", "i", "o", "u")
