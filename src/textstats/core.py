"""Core text statistics functionality."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TextStats:
    """Summary counts for a piece of text."""

    lines: int
    words: int
    characters: int


def analyze(text: str) -> TextStats:
    """Return line, word, and character counts for *text*.

    Words are separated using Python's normal whitespace rules. A final
    newline does not create an additional empty line.
    """
    lines = len(text.splitlines()) if text else 0
    words = len(text.split())
    return TextStats(lines=lines, words=words, characters=len(text))
