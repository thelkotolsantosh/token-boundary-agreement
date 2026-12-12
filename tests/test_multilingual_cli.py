"""Regression coverage for mixed-script splits and merged tokens.

Run from the project root with
    python evaluate.py examples/multilingual.jsonl
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'evaluate.py',
    'examples/multilingual.jsonl',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_multilingual_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = (
            {'records': 3,
             'exact_records': 1,
             'matched': 1,
             'missed': 1,
             'extra': 1,
             'micro_f1': 0.5}
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[1] = "examples/missing-input.jsonl"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
