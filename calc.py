"""Tiny math helpers used to smoke-test Keel."""


def add(a: int, b: int) -> int:
    for name, value in (("a", a), ("b", b)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(
                f"add() needs int arguments, got {type(value).__name__} for {name}"
            )
    return a + b
