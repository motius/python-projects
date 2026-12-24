"""Command-line interface for textstats."""

import argparse
import sys
from pathlib import Path

from .core import analyze


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Show basic statistics for text.")
    parser.add_argument(
        "file",
        nargs="?",
        type=Path,
        help="text file to inspect (reads standard input when omitted)",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        text = args.file.read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as error:
        print(f"textstats: {error}", file=sys.stderr)
        return 1

    stats = analyze(text)
    print(f"lines: {stats.lines}")
    print(f"words: {stats.words}")
    print(f"characters: {stats.characters}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
