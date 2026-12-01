"""Compare token boundaries in paired, lossless segmentations."""
import argparse
import json
import sys
from pathlib import Path


def boundaries(tokens):
    if not isinstance(tokens, list) or any(not isinstance(t, str) or not t for t in tokens):
        raise ValueError("expected an array of nonempty strings")
    offsets = set()
    end = 0
    for token in tokens[:-1]:
        end += len(token)
        offsets.add(end)
    return offsets


def evaluate(lines):
    records = matches = missed = extra = exact = 0
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            pair = json.loads(line)
            ref, pred = pair["reference"], pair["prediction"]
            gold, found = boundaries(ref), boundaries(pred)
            if "".join(ref) != "".join(pred):
                raise ValueError("segmentations reconstruct different text")
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"line {number}: {exc}") from exc
        records += 1
        matches += len(gold & found)
        missed += len(gold - found)
        extra += len(found - gold)
        exact += gold == found
    denominator = 2 * matches + missed + extra
    return dict(records=records, exact_records=exact, matched=matches, missed=missed,
                extra=extra, micro_f1=2 * matches / denominator if denominator else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path)
    args = parser.parse_args()
    try:
        with args.pairs.open(encoding="utf-8") as source:
            print(json.dumps(evaluate(source), indent=2))
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
