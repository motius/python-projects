# jlstats

`jlstats` is a small, dependency-free JSON Lines parser. It reads one JSON
object per line and prints a JSON summary containing the number of records and
the sorted union of top-level keys.

## Usage

From this directory:

```bash
printf '{"name":"Ada"}\n{"name":"Grace","score":10}\n' \
  | PYTHONPATH=src python -m jlstats.cli
# {"records": 2, "keys": ["name", "score"]}
```

Install it as a console script with `python -m pip install .`, then run
`jlstats events.jsonl`.

Malformed JSON and non-object records are reported with a non-zero exit code
and a line number.

## Development

Run the tests with:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```
