# writing

Use `writing` to check English prose in your terminal. Try a single sentence, look up the rule behind a finding or apply suggested edits to a draft.

This independent project uses [Answer.AI’s Slopometer](https://github.com/AnswerDotAI/slopometer) for its writing rules, grammatical analysis, scoring and suggested replacements. The wrapper shows findings in context, lists the vocabulary behind each public dictionary and applies suggested edits.

## Install

You need Python 3.11 or later. For a fresh checkout, run these commands from the project root with [uv](https://docs.astral.sh/uv/).

```sh
uv venv --python 3.12
source .venv/bin/activate
uv pip install -e .
```

If you already installed the project, run only `source .venv/bin/activate` from the project root in each new terminal. Slopometer downloads spaCy’s English model on first use and checks your text locally.

## Check a passage

Try the same word as a verb and a noun.

```sh
printf '%s\n' 'The delay impacted sales.' 'We measured the impact on sales.' | writing check
```

```text
Line 1: The delay impacted sales.

  Rule:        verb_banned
  Description: Words banned as verbs, caught by lemma and POS
  Match:       impacted
  Suggestion:  affect
  Penalty:     10
```

In the first sentence, “impacted” is the verb. In the second, “measured” is the verb and “impact” is a noun. Only the first sentence triggers this check.

The penalty is the weight Slopometer gives the finding. Some observations, such as passive voice, have zero weight and still appear in the report.

To check your own prose, run `writing check`, paste plain text or Markdown and press Ctrl+D on a new line. Each submission starts a fresh check.

## Explore the rules

```sh
writing rules
writing rules verb_banned
writing rules banned | grep leverage
```

With no name, `writing rules` lists one check per line. Give a name to see the description, scope and base weight. For `banned`, `hedges`, `noting`, `transitions` and `wordy`, you also get the full vocabulary and any suggested replacements.

## Apply suggestions

`writing apply` checks the passage and substitutes suggested words literally. Review the result for tense and meaning. In the sales example, the command produces “The delay affect sales.” To keep the past tense, write “The delay affected sales.”

The command writes the draft to standard output and the edit report to standard error. You can pipe the draft into another check while reading the report in your terminal.

```sh
printf '%s\n' 'We leverage data.' 'The report was written by Jill.' | writing apply | writing check
```

| Report status | What happened |
| --- | --- |
| `APPLIED` | The command replaced the matched text. |
| `SKIPPED` | Slopometer supplied no replacement. |
| `CONFLICT` | Two replacements overlapped. The command left both spans unchanged regardless of penalty. |

To save the draft and report separately, choose two new files. The shell empties existing output files before the command runs.

```sh
writing check < draft.md
writing apply < draft.md > revised.md 2> findings.log
writing check < revised.md
```

## Use from Python or clikernel

Python callers can import `check`, `apply` and `rules` from `writing`. In a clikernel environment with the project installed, look for `writing.skill` in `list_pyskills()`.

```python
import writing.skill
doc(writing.skill)
writing.skill.check("We leverage data.")
```

The [deployment guide](docs/deploy.md) covers installation in a separate kernel environment.

## License

This project is licensed under the [Apache License, Version 2.0](LICENSE).
