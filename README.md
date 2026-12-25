# textstats

`textstats` is a tiny, dependency-free command-line tool that reports the
number of lines, words, and characters in a text file or standard input.

## Usage

Run directly from a checkout:

```bash
PYTHONPATH=src python -m textstats.cli README.md
printf 'one two\nthree\n' | PYTHONPATH=src python -m textstats.cli
PYTHONPATH=src python -m textstats.cli --json README.md
```

Use `--json` when the counts need to be consumed by another program.

Install as a console script with:

```bash
python -m pip install .
textstats README.md
```

## Development

The project uses only the Python standard library. Run the tests with:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Tests run automatically on every push to `main` and on pull requests for
Python 3.9 through 3.13. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and
pull request guidance.

## License

MIT
