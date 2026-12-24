# csvpeek

`csvpeek` is a small, dependency-free data-parsing project. It reads a
header-based CSV file and prints a JSON summary containing the column names and
number of data rows.

## Usage

From this directory:

```bash
PYTHONPATH=src python -m csvpeek.cli data.csv
printf 'name,score\nAda,10\n' | PYTHONPATH=src python -m csvpeek.cli
# {"columns": ["name", "score"], "rows": 1}
```

Install it as a console script with `python -m pip install .`, then run
`csvpeek data.csv`.

## Development

Run the tests with:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```
