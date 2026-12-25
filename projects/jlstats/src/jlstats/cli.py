"""Command-line interface for jlstats."""

import argparse
import json
import sys
from pathlib import Path

from .core import summarize_jsonl


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize a JSON Lines document.")
    parser.add_argument("file", nargs="?", type=Path, help="JSONL file; reads stdin when omitted")
    args = parser.parse_args()

    try:
        if args.file:
            with args.file.open("r", encoding="utf-8") as stream:
                summary = summarize_jsonl(stream)
        else:
            summary = summarize_jsonl(sys.stdin)
    except (OSError, ValueError) as error:
        print(f"jlstats: {error}", file=sys.stderr)
        return 1

    print(json.dumps({"records": summary.records, "keys": list(summary.keys)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
