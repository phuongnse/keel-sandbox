"""Tiny math helpers used to smoke-test Keel."""


def add(a: int, b: int) -> int:
    for value in (a, b):
        if not isinstance(value, int):
            raise TypeError(f"add() needs int arguments, got {type(value).__name__}")
    return a + b
