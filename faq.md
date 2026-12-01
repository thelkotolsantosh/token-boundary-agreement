# FAQ

## 1. What is this project?

A batch evaluator for alternative tokenizations of the same text.

## 2. What problem does it solve?

It reveals excess and missing token splits before switching tokenizers.

## 3. What is its primary purpose?

Compare predicted split positions to a reference corpus.

## 4. What are its key features?

It reports extra, missed and matched boundaries, exact records and micro-F1.

## 5. Which programming language is used?

Python handles Unicode strings and set comparisons.

## 6. Which frameworks and technologies are used?

The standard json and argparse modules supply parsing and the CLI.

## 7. What are the system requirements?

Python 3.9+ and a UTF-8 paired corpus suffice.

## 8. How do I install it?

Download the source and open a terminal in its root directory.

## 9. How do I configure it?

Pass a file path. Input alignment and normalization must be handled before evaluation.

## 10. How do I run it?

Run python evaluate.py examples/pairs.jsonl from the repository root.

## 11. How is the project structured?

The CLI and scoring logic share evaluate.py. Synthetic pairs and unit tests have separate directories.

## 12. How does the application work?

Cumulative token lengths identify internal boundaries. Intersection counts matches per record.

## 13. What inputs does it accept?

Each JSON line holds reference and prediction arrays whose concatenations must match.

## 14. What outputs does it produce?

A JSON object summarizes corpus totals. Undefined F1 is reported as null.

## 15. How can I customize it?

Call evaluate(lines) on filtered records to score one language or domain.

## 16. How are errors handled?

Invalid pairs stop processing with a physical line number and a nonzero exit status.

## 17. What are the common problems?

Tokenizer markers or stripped spaces frequently prevent exact reconstruction.

## 18. How can I troubleshoot it?

Concatenate both arrays in the flagged pair and compare case, whitespace and Unicode normalization.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v.

## 20. How can I contribute?

Include an example where the expected boundary counts can be checked by hand.

## 21. What are its current limitations?

The tool requires lossless segmentation and does not align differing strings.

## 22. Is it suitable for production?

It can run as an offline evaluation step after validating corpus size and format.

## 23. What future improvements are possible?

A future report could break down scores by language or document type.

## 24. What security considerations should users know?

Keep sensitive corpora local and bound the maximum line size for untrusted exports.

## 25. Where can users find additional documentation?

README.md explains input preparation, the score and sample results.

