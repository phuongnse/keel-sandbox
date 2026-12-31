"""Parity helpers for whole numbers."""


def is_even(a: int) -> bool:
    return a % 2 == 0


def is_odd(a: int) -> bool:
    return not is_even(a)
