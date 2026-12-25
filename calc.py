"""Tiny math helpers used to smoke-test Keel."""


def add(a: int, b: int) -> int:
    if not isinstance(a, int):
        raise TypeError(f"add() expects int, got {type(a).__name__} for a")
    if not isinstance(b, int):
        raise TypeError(f"add() expects int, got {type(b).__name__} for b")
    return a + b
