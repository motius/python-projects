"""Command-line interface for slugger."""

import argparse

from .core import slugify


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a phrase to a URL slug.")
    parser.add_argument("text", nargs="+", help="phrase to convert")
    args = parser.parse_args()
    print(slugify(" ".join(args.text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
