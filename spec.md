# Learn to write with Slopometer

Design draft for owner review. The first version makes two existing capabilities easier to use from the terminal. People and AI assistants use the same commands.

## Practice and exploration

| Proposed command | Result |
| --- | --- |
| `writing check` | Read a passage from standard input. Show each finding with its line, matched text or document observation, check name, built-in description and any suggestion Slopometer supplies. |
| `writing apply` | Check the passage from standard input, apply Slopometer’s suggested replacements and print the revised draft. |
| `writing rules` | List the installed checks by name with their built-in descriptions. |
| `writing rules verb_banned` | Look up a check by name and show its description, scope and base weight without submitting prose. |

Both `check` and `apply` call Slopometer’s local `score_text` with `min_words=0` so even one sentence works. The feedback and rule list share Slopometer’s registry. Each submission runs afresh. No passage history, external language model or custom lesson catalogue is needed.

## Try a passage

```sh
printf '%s\n' 'The delay impacted sales.' 'We measured the impact on sales.' | writing check
```

Expected feedback from the proposed interface is

```text
Line 1   verb_banned   “impacted”
Words banned as verbs, caught by lemma and POS
Suggested word: affect
```

The second sentence triggers no finding. Looking up `verb_banned` returns the same description. Submit “The delay affected sales.” and the tool reports no matches. A finding with zero weight still appears, as with “The report was written by Jill.” A finding without a suggestion still shows its description.

`writing check` reports “No prose to check” for empty input or code alone. An unknown rule points to `writing rules`.

## Apply suggestions

```sh
printf '%s\n' 'We leverage customer feedback.' 'The report was written by Jill.' | writing apply
```

Expected standard output

```text
We use customer feedback.
The report was written by Jill.
```

The first finding supplies “use”. The passive voice finding has no replacement, so the second sentence stays intact. The learner can pipe the output into `writing check` for another pass.

Apply each nonempty suggestion literally at its original character offsets, working from the end of the passage backwards. Leave overlapping replacements for review. Preserve everything outside the replaced spans. If nothing applies, return the original input. Only the draft goes to standard output. Report skipped conflicts and errors on standard error. If scoring fails, exit unsuccessfully without emitting a partial draft.

## Decisions and limits

The owner chose built-in descriptions only. This supersedes the earlier proposal to write lessons for every check. The example above illustrates expected behaviour in this specification. The tool does not supply worked examples or grammatical breakdowns. Learners can try contrasting sentences themselves.

The owner added `writing apply` to produce the draft described in the [intent](intent.md). This replaces the earlier proposal to leave every edit to the learner. `writing check` remains read-only. The proposed literal substitutions can change tense or meaning. For example, “The delay impacted sales” becomes “The delay affect sales”. Slopometer gives that result zero penalties, so the learner still needs to review it.

This draft follows the project intent at `36b8a2b` and Anthropic Design skill at `cc423bc`. The examples use Slopometer 0.0.15 and spaCy 3.8.21 with the English medium model 3.8.0.
