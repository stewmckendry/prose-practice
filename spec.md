# Learn to write with Slopometer

Design draft for owner review. The first version makes two existing capabilities easier to use from the terminal. People and AI assistants use the same commands.

## Practice and exploration

| Proposed command | Result |
| --- | --- |
| `writing check` | Read a passage from standard input. Show each finding with its line, matched text or document observation, check name, built-in description and any suggestion Slopometer supplies. |
| `writing rules` | List the installed checks by name with their built-in descriptions. |
| `writing rules verb_banned` | Look up a check by name and show its description, scope and base weight without submitting prose. |

Use Slopometer’s local `score_text` with `min_words=0` to check even one sentence. Read the descriptions from the same registry for both commands. Each submission runs afresh. No passage history, external language model or custom lesson catalogue is needed.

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

Empty input or code alone yields “No prose to check.” An unknown rule points to `writing rules`. Scoring errors remain visible so a failed run cannot look like a clean passage.

## Decisions and limits

The owner chose built-in descriptions only. This supersedes the earlier proposal to write lessons for every check. The example above illustrates expected behaviour in this specification. The tool does not supply worked examples or grammatical breakdowns. Learners can try contrasting sentences themselves.

The [intent](intent.md) also favours a revised passage where possible. Slopometer suggests “affect” for “impacted”. It gives both “The delay affected sales” and “The delay affect sales” zero penalties. For owner review, the proposal is to display the original suggestion, leave the edit to the learner and defer whole-passage rewrites.

This draft follows the project intent at `36b8a2b` and Anthropic Design skill at `cc423bc`. The examples use Slopometer 0.0.15 and spaCy 3.8.21 with the English medium model 3.8.0.
