# prose-practice

Use `writing` to practise editing English prose in your terminal or in Python. Check a passage, look up the rule behind a finding or try a suggested revision.

[Answer.AI’s Slopometer](https://github.com/AnswerDotAI/slopometer) supplies the checks, grammatical analysis, penalties and suggestions. This independent project shows each finding beside the original line, lists the vocabulary behind a rule and applies suggested edits.

## Install

You need Git and Python 3.11 or later. To install [release v0.1.0](https://github.com/stewmckendry/prose-practice/releases/tag/v0.1.0) in a new virtual environment on Linux or macOS, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "writing @ git+https://github.com/stewmckendry/prose-practice.git@v0.1.0"
```

In a new terminal, run `source .venv/bin/activate` from the same directory. If you plan to change the source, use the [editable install](docs/plan.md) instead.

Slopometer downloads spaCy’s English model the first time it needs to parse prose. It checks your text locally.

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

## Use from Python

```python
from writing import apply, check, rules

print(check("We leverage data."))
print(rules("banned"))
draft, report = apply("We leverage data.")
print(draft)  # We use data.
```

See the [command and Python reference](docs/spec.md) for return values and error messages. To use the same functions from Codex, [install the pyskill in clikernel](docs/deploy.md#install-or-update-a-clikernel-environment).

## Project guides

- [Practise with a sentence](docs/intent.md)
- [Develop and test the package](docs/plan.md)
- [Trace a request through the architecture](docs/design.md)
- [Check continuous integration and publish a release](docs/deploy.md)

I used [Anthropic’s AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) to develop prose-practice. I adapted its six stages into [project skills](.agents/skills/), one each for planning, design, development, testing, deployment and maintenance.

## License

This project is licensed under the [Apache License, Version 2.0](LICENSE).
