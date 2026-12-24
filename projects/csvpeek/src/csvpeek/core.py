"""Core CSV parsing and summary functionality."""

import csv
from dataclasses import dataclass
from typing import TextIO


@dataclass(frozen=True)
class CsvSummary:
    """A compact description of a CSV document."""

    columns: tuple[str, ...]
    rows: int


def summarize_csv(stream: TextIO) -> CsvSummary:
    """Read a header-based CSV stream and return its columns and row count."""
    reader = csv.DictReader(stream)
    columns = tuple(reader.fieldnames or ())
    rows = sum(1 for _ in reader)
    return CsvSummary(columns=columns, rows=rows)
