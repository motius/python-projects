"""Core JSON Lines parsing and summary functionality."""

import json
from dataclasses import dataclass
from typing import Iterable, Mapping


@dataclass(frozen=True)
class JsonlSummary:
    """A compact description of JSON objects in a JSON Lines stream."""

    records: int
    keys: tuple[str, ...]


def summarize_jsonl(lines: Iterable[str]) -> JsonlSummary:
    """Parse non-empty JSON Lines and return record count and object keys.

    Each non-empty line must contain a JSON object. A ``ValueError`` identifies
    the line number when malformed JSON or a non-object value is encountered.
    """
    records = 0
    keys: set[str] = set()
    for line_number, raw_line in enumerate(lines, start=1):
        if not raw_line.strip():
            continue
        try:
            value = json.loads(raw_line)
        except json.JSONDecodeError as error:
            raise ValueError(f"invalid JSON on line {line_number}: {error.msg}") from error
        if not isinstance(value, Mapping):
            raise ValueError(f"line {line_number} is not a JSON object")
        records += 1
        keys.update(str(key) for key in value)
    return JsonlSummary(records=records, keys=tuple(sorted(keys)))
