# Token Boundary Agreement

Evaluate a tokenizer against reference segmentations before changing a text processing pipeline. The report distinguishes missed splits from extra splits and counts exactly segmented records.

## Quick start

Download the repository and run from its root with Python 3.9 or newer. The program uses only the standard library.

```sh
python evaluate.py examples/pairs.jsonl
python -m unittest discover -s tests -v
```

Each UTF-8 JSON Lines object contains reference and prediction arrays of nonempty strings. Tokens must reconstruct identical text, including whitespace. Empty arrays represent empty text. Blank lines are ignored. Supply your file as the positional argument and redirect stdout to save the report.

## Interpreting the sample

Three records contain two matched splits, one missed split and one extra split. Only one record matches exactly. The corpus micro-F1 is 2/3. A split is the Unicode code-point offset between adjacent tokens. Record endpoints are excluded. If neither side has any splits, F1 is null.

## Project layout

evaluate.py reads one pair at a time and compares sets of offsets. examples/pairs.jsonl provides synthetic data. tests/test_evaluate.py checks scoring and invalid inputs. Memory scales with the largest record. Use lossless surface tokens before adding model-specific markers or normalizing text. See faq.md for input preparation and CONTRIBUTING.md for development. MIT license.
