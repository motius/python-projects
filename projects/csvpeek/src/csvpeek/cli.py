"""Command-line interface for csvpeek."""

import argparse
import json
import sys
from pathlib import Path

from .core import summarize_csv


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize a header-based CSV file.")
    parser.add_argument("file", nargs="?", type=Path, help="CSV file; reads stdin when omitted")
    args = parser.parse_args()

    try:
        if args.file:
            with args.file.open("r", encoding="utf-8", newline="") as stream:
                summary = summarize_csv(stream)
        else:
            summary = summarize_csv(sys.stdin)
    except OSError as error:
        print(f"csvpeek: {error}", file=sys.stderr)
        return 1

    print(json.dumps({"columns": list(summary.columns), "rows": summary.rows}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
