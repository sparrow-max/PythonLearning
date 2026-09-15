"""Formatting helpers exported by study_tools."""

from collections.abc import Iterable


def bullet_list(items: Iterable[str]) -> str:
    """Render each item as a Markdown-style bullet."""
    return "\n".join(f"- {item}" for item in items)


def format_report(title: str, lines: Iterable[str]) -> str:
    """Put a title before a sequence of report lines."""
    return "\n".join([title, *lines])
