# Build the writing command

Approved for implementation in five commits. The [intent](intent.md) and [specification](spec.md) cover two ways to learn from the terminal. A writer or AI assistant can submit a passage for feedback or explore a rule without a passage. Slopometer 0.0.15 is installed locally. The commands below describe the planned wrapper.

The learning goal includes understanding grammar and preserving meaning. The first release exposes the library’s descriptions and literal suggestions. A learner can compare examples by resubmitting them. A low score cannot verify tense or meaning.

## Repository layout

```text
slopometer/
├── .agents/skills/    Project skills
├── .venv/             Existing local environment, outside Git
├── docs/
│   ├── intent.md      Learning goals
│   ├── spec.md        Agreed behaviour
│   ├── plan.md        Implementation and verification
│   ├── design.md      Architecture diagrams
│   └── deploy.md      Deployment steps
├── pyproject.toml     New package metadata and writing entry point
├── writing/
│   ├── __init__.py    Public functions
│   ├── core.py        Command-line and Python interfaces
│   └── skill.py       Guidance and functions for pyskills
└── test_writing.py    New checks for editing correctness
```

Import Slopometer’s Python library directly. It owns `score_text`, the rule registry, the public vocabulary dictionaries and the `Result` and `Finding` objects. Import the registry as `registry` so the wrapper can call its own lookup function `rules`. The wrapper formats feedback and applies edits in memory.

## Interface contracts

| Terminal command | Python call | Return value |
| --- | --- | --- |
| `writing check` | `check(text)` | Formatted feedback as a string |
| `writing apply` | `apply(text)` | A pair containing the revised string and a list of `(finding, status)` pairs |
| `writing rules` | `rules()` | Alphabetical index as a string |
| `writing rules banned` | `rules(name)` | Detail for one registered name as a string |
| `writing --help` | `main()` | Usage on standard output and a successful exit |

### Command handling

Use Python’s `argparse` in `main()`. Only passage commands read standard input. Read the entire passage once, preserving whitespace and the presence or absence of a final newline. Each call scores its own input. Keep terminal output in `main()` so Python callers can use the results directly.

Write feedback, rule listings or the completed draft to standard output. For `apply`, write one line per finding to standard error with the status, rule, match and any applied replacement. A skipped edit is a successful run. Unknown names and scoring failures produce a diagnostic on standard error and a nonzero exit. On failure, emit no partial draft.

### Rule index and detail

1. Load `slopometer.score` to register the installed checks. With no name, sort by name and return one line per check with its built-in description. Omit headings so `writing rules | wc -l` counts checks.
2. With a name, look up the registered function. Show its name, description, scope and base weight. For an unknown name, direct the caller to `writing rules`.
3. If `slopometer.lexicon` publicly exports a dictionary under that name, append every entry alphabetically, one per line. Show “no suggestion” for an absent replacement. For other checks, return the metadata alone.

The installed version has 36 checks and five public dictionaries. The counts below describe the current installation. Read the live data on each run.

| Name | Entries |
| --- | ---: |
| `banned` | 45 |
| `hedges` | 30 |
| `noting` | 9 |
| `transitions` | 6 |
| `wordy` | 9 |

### Passage feedback

1. Call `score_text(text, min_words=0)` so a single sentence works. If the scored word count is zero, return “No prose to check”. For scored prose with an empty findings list, report no matches.
2. Keep Slopometer’s finding order. Use `Result.location(finding)` to retrieve the source line. Show the rule name, its registry description, the match or document observation, any suggestion and the actual penalty. A zero-weight observation such as passive voice still appears.

### Applying suggestions

1. Call `score_text(text, min_words=0)` once on the original passage. Mark findings without a nonempty suggestion `SKIPPED`. They cannot conflict with an edit.
2. Compare each pair of candidate spans before editing. Two spans overlap when `a.start < b.end` and `b.start < a.end`. Mark both `CONFLICT` regardless of weight. Compare even previously marked candidates so a chain of overlaps leaves every participant unchanged. Adjacent spans share no characters.
3. Apply the remaining suggestions in descending start order with `text[:f.start] + f.suggestion + text[f.end:]`. Mark each `APPLIED`. Working backwards preserves the original positions even when replacement lengths differ.
4. Return the draft and statuses in the original finding order. If nothing applies, return the input unchanged. A replacement is literal. For example, “impacted” becomes “affect”, which may need a tense correction.

### Composing commands

```sh
writing rules | grep verb
writing rules banned | grep leverage
printf '%s\n' 'We leverage data.' | writing apply | writing check
writing apply < draft.md > revised.md 2> findings.log
```

The pipeline checks “We use data.” The edit report stays out of the passage. In the last example the shell saves the revised draft and the findings separately.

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

1. Register `writing.core:main` as the console command and `writing.skill` as the pyskill in `pyproject.toml`. The pyskill integration replaces the original single-module layout. Slopometer remains the only runtime dependency. Install the project in editable mode in the existing virtual environment. Use Python’s standard argument parser and streams.
2. Implement both rule views from the registry and public dictionaries.
3. Implement `check` with the same registry descriptions and Slopometer’s source locations.
4. Implement `apply` and the separate report stream. Keep conflict detection independent of edit order.
5. Exercise the installed command and run the focused checks below. Compare the behaviour with the specification before committing.

The largest risk is silently editing the wrong occurrence. A global replacement could also change a matching word inside inline code. Slopometer already locates the exact characters. Python slicing uses those positions directly. Exhash would require converting them to line edits for a passage that never leaves memory.

## Verification

Keep focused checks in `test_writing.py` using Python’s standard library. Cover the experiment above with real findings, including a repeated word in inline code that must stay unchanged. Give overlapping suggestions different penalties. Expect both original spans to remain unchanged and both findings to appear as `CONFLICT`. Check that nested replacements also conflict while adjacent and unrelated replacements still apply.

Run `python -m unittest` in the project environment. Try the specification’s examples through the installed command.

- Compare the index with the live registry. In `banned`, verify that “leverage” shows “use” and “synergy” shows “no suggestion”. Inspect `passive` for metadata only. Try an unknown name.
- Check a short sentence, a passive observation, no matches, empty input and fenced code.
- Confirm that unchanged input without a final newline round-trips and that scoring failure produces no draft. Pipe `apply` into `check` to verify that diagnostics stay out of the passage.

## Approved size

The original allowance of 80 production lines including packaging and 30 test lines covered the single-module command and focused checks for silent editing errors. The subsequent package split adds a pyskill entry point and reuses the same functions.
