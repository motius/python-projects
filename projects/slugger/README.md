# slugger

`slugger` is a small, dependency-free Python project that turns a phrase into
an ASCII, lowercase URL slug.

## Usage

From this directory:

```bash
PYTHONPATH=src python -m slugger.cli "A Great Article: Part 1"
# a-great-article-part-1
```

Install it as a console script with `python -m pip install .`, then run:

```bash
slugger "Crème brûlée"
# creme-brulee
```

## Development

Run the tests with:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```
