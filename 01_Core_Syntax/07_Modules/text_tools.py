"""Text helpers used by the Chapter 7 custom-module lesson."""


def normalize(text: str) -> str:
    """Collapse whitespace and convert text to lowercase."""
    return " ".join(text.split()).lower()


def word_count(text: str) -> int:
    """Count words after normalizing whitespace."""
    cleaned = normalize(text)
    return len(cleaned.split())


def make_slug(text: str) -> str:
    """Create a simple hyphen-separated slug."""
    return normalize(text).replace(" ", "-")


if __name__ == "__main__":
    sample = "  Python   Modules  "
    print(normalize(sample))
    print(word_count(sample))
