import unittest
from evaluate import evaluate


class EvaluationTests(unittest.TestCase):
    def test_example(self):
        with open("examples/pairs.jsonl", encoding="utf-8") as source:
            self.assertEqual(evaluate(source), dict(records=3, exact_records=1, matched=2,
                             missed=1, extra=1, micro_f1=2/3))

    def test_no_boundaries(self):
        result = evaluate(['{"reference":[],"prediction":[]}'])
        self.assertIsNone(result["micro_f1"])
        self.assertEqual(result["exact_records"], 1)

    def test_reject_different_text(self):
        with self.assertRaisesRegex(ValueError, "line 2"):
            evaluate([" ", '{"reference":["a"],"prediction":["A"]}'])

    def test_invalid_tokens(self):
        for value in ['[""]', '["x",1]', '"abc"']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                evaluate(['{"reference":[],"prediction":' + value + '}'])
