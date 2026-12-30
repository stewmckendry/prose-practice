# Developing `writing`

From the root of a fresh checkout, create a virtual environment with [uv](https://docs.astral.sh/uv/) and install the package in editable mode.

```sh
uv venv --python 3.12
source .venv/bin/activate
uv pip install -e .
python -m unittest -v
```

In a new terminal, run `source .venv/bin/activate` again. Each invocation of `writing` loads the current Python source. Repeat `uv pip install -e .` after changing dependencies or entry points in [pyproject.toml](../pyproject.toml).

## Where to make changes

[writing/core.py](../writing/core.py) calls Slopometer’s Python library directly. The terminal command, [Python package](../writing/__init__.py) and [pyskill](../writing/skill.py) share the same functions.

| Function | Responsibility |
| --- | --- |
| `main()` | Parse arguments with `argparse`, read the passage and write the [command output](spec.md). |
| `rules(name=None)` | Look up checks in `slopometer.core.rules` and vocabulary in `slopometer.lexicon`. |
| `check(text)` | Use `Result.location(finding)` to show the original line beside each finding. |
| `apply(text)` | Choose edits, build the draft and pair each finding with its status. |

Importing `slopometer.score` registers the checks. Both passage functions call `score_text(text, min_words=0)` once. The [architecture diagrams](design.md) show how Slopometer parses a passage and locates each match.

## How edits use character positions

Try a sentence with the same word in prose and inline code.

```sh
printf '%s\n' '- We **leverage** data to enhance reports. Keep `leverage` in code.' | writing apply
```

```text
- We **use** data to improve reports. Keep `leverage` in code.
```

Slopometer flags both “leverage” and its bold formatting. The formatting check offers no replacement. It appears in the report as `SKIPPED` and leaves the word eligible for editing. A global search and replace would also change the example in code.

`apply` compares every pair of findings with nonempty suggestions. Two spans overlap when `a.start < b.end and b.start < a.end`. Both get `CONFLICT`. The comparison includes spans already in conflict to catch chains of overlaps. Adjacent spans share no characters.

For each remaining edit, `apply` builds `text[:f.start] + f.suggestion + text[f.end:]`. It starts at the end of the passage to keep earlier positions valid when a replacement changes length. In the report, findings appear in Slopometer’s original order.

## Checking changes

[test_writing.py](../test_writing.py) covers short passages, vocabulary lookup, separate output streams and the Markdown example above. The conflict test supplies findings with different penalties and checks nested, chained, adjacent and independent edits.

To reproduce the first model download without disturbing your cache, run the output test with a temporary cache and network access.

```sh
XDG_CACHE_HOME="$(mktemp -d)" python -m unittest -v test_writing.TestWriting.test_output_streams
```

The [Tests workflow](deploy.md#continuous-integration) also checks a regular installation in a fresh environment.
