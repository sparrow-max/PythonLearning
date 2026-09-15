"""Small custom module used by the Chapter 7 import lessons."""


def clamp(value: int, lower: int, upper: int) -> int:
    """Keep value inside the inclusive lower/upper range."""
    if lower > upper:
        raise ValueError("lower must not be greater than upper")
    return max(lower, min(value, upper))


def average(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def is_even(number: int) -> bool:
    """Return whether number is divisible by two."""
    return number % 2 == 0


if __name__ == "__main__":
    print(clamp(120, 0, 100))
    print(average([10.0, 20.0]))
