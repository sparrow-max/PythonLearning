"""Numeric helpers exported by study_tools."""

from collections.abc import Iterable


def mean(values: Iterable[float]) -> float:
    """Return the mean of a non-empty iterable."""
    numbers = list(values)
    if not numbers:
        raise ValueError("values must not be empty")
    return sum(numbers) / len(numbers)


def highest(values: Iterable[float]) -> float:
    """Return the largest value in a non-empty iterable."""
    numbers = list(values)
    if not numbers:
        raise ValueError("values must not be empty")
    return max(numbers)
