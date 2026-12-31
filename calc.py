"""Tiny math helpers used to smoke-test Keel."""


def add(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("add() needs two int arguments")
    return a + b
