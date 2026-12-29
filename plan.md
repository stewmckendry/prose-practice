# Build the writing command

Draft awaiting engineering approval. The project has a [learning goal](intent.md), an [accepted design](spec.md) and a local installation of Slopometer 0.0.15. There is no wrapper or earlier build plan.

The learning goal includes understanding grammar and preserving meaning. The first release exposes the library’s descriptions and literal suggestions. A learner can compare examples by resubmitting them. A low score cannot verify tense or meaning.

## Experiment before implementation

Which findings should count as competing edits? From the project root, run

```sh
printf '%s\n' '- We **leverage** data to enhance reports.' | .venv/bin/slopometer --min-words 0 --json
```

Slopometer suggested “use” for “leverage” and “improve” for “enhance”. It also flagged the bold formatting around “leverage” with no replacement. Counting all three findings as edits would block the first change. Only two are replacements. The expected draft preserves the formatting.

```text
- We **use** data to improve reports.
```

## Implementation order

1. Register `writing` in `pyproject.toml` as a console command for a single module, `writing.py`. Declare Slopometer as the only runtime dependency. Install the project in editable mode in the existing virtual environment. Use Python’s standard argument parser and streams.
2. Load Slopometer’s scoring module to populate the registry. Use it for the index and named lookup. For a registered name exported by `slopometer.lexicon`, list the dictionary entries directly, including entries without suggestions. Keep private dictionaries internal. Check that `writing rules banned | grep leverage` shows the replacement and that the unfiltered list includes “synergy”.
3. Share registry descriptions with `check`. Read standard input once for either passage command and call `score_text` once with `min_words=0`. For feedback, use the result’s word count, locations and findings, including those with zero weight.
4. Implement `apply` in the same module. Consider only nonempty suggestions. Identify overlapping intervals before changing the text, excluding every participant in a conflict. Adjacent spans are independent. Slice from right to left. Return the draft and each finding’s status so the command can send the report to standard error and write the draft once without adding a newline.
5. Exercise the installed command and run the focused checks below. Compare the behaviour with the specification before committing.

The largest risk is silently editing the wrong occurrence. A global replacement could also change a matching word inside inline code. Slopometer already locates the exact characters. Python slicing uses those positions directly. Exhash would require converting them to line edits for a passage that never leaves memory.

## Verification

Keep focused checks in `test_writing.py` using Python’s standard library. Cover the experiment above with real findings, including a repeated word in inline code that must stay unchanged. Give overlapping suggestions different penalties. Expect both original spans to remain unchanged and both findings to appear as `CONFLICT`. Check that nested replacements also conflict while adjacent and unrelated replacements still apply.

Run `python -m unittest` in the project environment. Try the specification’s examples through the installed command. Compare rule names and descriptions with the live registry. Check a short sentence, a passive observation, no matches, empty input, fenced code and an unknown rule. Confirm that unchanged input without a final newline round-trips and that scoring failure produces no draft. Pipe `apply` into `check` to verify that diagnostics stay out of the passage.

## Proposed size

Allow up to 80 production lines including packaging and 30 test lines. The estimate covers one module, a console entry point and focused checks for silent editing errors. Reuse the library’s scoring, locations and registry. No new editing dependency or lesson store is needed.
