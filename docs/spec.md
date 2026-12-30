# Command and Python reference

Run `writing --help` for command usage. In Python, import the same operations with `from writing import check, apply, rules`.

| Command | Python call | Python return value |
| --- | --- | --- |
| `writing check` | `check(text)` | Feedback as a string |
| `writing apply` | `apply(text)` | A pair containing the draft string and a list of `(Finding, status)` pairs |
| `writing rules` | `rules()` | An alphabetical index as a string |
| `writing rules banned` | `rules("banned")` | Details for one check as a string |

`check` and `apply` read plain text or Markdown from standard input until the end of the stream. In Python, pass the passage itself. If you pass a file name, Slopometer scores the name as prose. Scoring runs locally, even for a single sentence. Neither function saves your text.

## Reading feedback

`writing check` prints findings in Slopometer’s order. Each includes the original line, rule name, built-in description, match or document observation, suggested wording if available and penalty. See the [verb example](../README.md#check-a-passage).

A penalty is the weight of that particular finding. A zero-weight observation still appears. For example, `passive` identifies passive voice without adding to the score.

| Result | Message |
| --- | --- |
| Slopometer counted no prose words, as with empty input or a fenced code block | `No prose to check` |
| Slopometer scored the prose and found no matches | `No matches in the scored prose.` |

## Looking up a rule

`writing rules` prints one name and description per line. Run `writing rules | wc -l` to count the checks in your installation. Neither form of `rules` reads standard input.

Pass a name to see the rule’s description, scope and base weight. If Slopometer exports a dictionary under that name, the command lists its entries alphabetically. For example, `writing rules banned | grep leverage` shows “leverage” and “use”. The entry for “synergy” says “no suggestion”. Checks such as `passive` have no vocabulary table.

An unknown name raises `ValueError` in Python. The command prints an error on standard error, points you to `writing rules` and exits with status 2.

## Applying suggestions

```sh
printf '%s\n' 'We leverage customer feedback.' 'The report was written by Jill.' | writing apply
```

Standard output contains the draft.

```text
We use customer feedback.
The report was written by Jill.
```

The command writes the report to standard error. On first use, Slopometer can also print a download notice there.

```text
[APPLIED] banned 'leverage' -> 'use'
[SKIPPED] passive 'report was written'
```

| Status | Effect on the draft |
| --- | --- |
| `APPLIED` | Replace the matched characters literally. Review tense and meaning. |
| `SKIPPED` | No suggestion. This finding cannot block another edit. |
| `CONFLICT` | Leave every overlapping replacement unapplied, regardless of penalty. |

The report lists every finding in scoring order. If no edits apply, the draft equals the input. The command adds no final newline. A skipped edit or conflict still counts as a successful run. If scoring fails, the command reports the error on standard error and exits with status 2 without printing a draft.

Run `writing apply < draft.md | writing check` to check the revised text. The edit report stays in the terminal.
