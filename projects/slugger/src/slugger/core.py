"""Core slug generation functionality."""

import re
import unicodedata


_SEPARATOR_RE = re.compile(r"[^a-z0-9]+")


def slugify(value: str) -> str:
    """Return a lowercase, ASCII, hyphen-separated slug for *value*."""
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = _SEPARATOR_RE.sub("-", ascii_text.lower()).strip("-")
    return slug
