# Contributing to textstats

Thanks for helping improve `textstats`.

## Development setup

The project supports Python 3.9 and newer and uses only the Python standard library.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --editable .
```

## Run the tests

Run the complete test suite with:

```bash
python -m unittest discover -s tests -v
```

Please add or update tests when changing behavior. The GitHub Actions workflow runs the suite on every push to `main` and on pull requests across the supported Python versions.

## Pull requests

Keep changes focused and explain:

- what changed and why;
- how you tested it; and
- any compatibility or documentation considerations.

Documentation improvements and small, self-contained fixes are welcome. Please open an issue first for larger behavior changes so the approach can be discussed before implementation.
