# Learn to write with Slopometer

The owner endorsed a thin command-line wrapper around Slopometer’s Python library. People and AI assistants use the same commands. Slopometer supplies the checks, descriptions, penalties and suggestions. The wrapper presents findings in context, exposes the rule registry and applies replacements.

## Practice and exploration

| Command | Result |
| --- | --- |
| `writing check` | Read a passage from standard input. Show the source line, matched text or document observation, check name, built-in description, any suggestion and the finding’s penalty. |
| `writing apply` | Check the passage from standard input, apply Slopometer’s suggested replacements and print the revised draft. |
| `writing rules` | Browse an alphabetical index with one line per check showing its name and built-in description. |
| `writing rules <name>` | Inspect one check’s description, scope and base weight. Include the full vocabulary and suggested replacements where Slopometer exposes a list. |

Both `check` and `apply` call Slopometer’s local `score_text` with `min_words=0` so even one sentence works. The feedback and rule list share Slopometer’s registry. Each submission runs afresh. No passage history, external language model or custom lesson catalogue is needed.

## Explore a rule

`writing rules banned` lists all 45 entries in the installed version, including phrases and words with no replacement. Print each entry and its suggestion on the same line, sorted alphabetically. For example, `writing rules banned | grep leverage` shows “leverage” and “use”. The entry for “synergy” says “no suggestion”.

The same lookup works for `hedges`, `noting`, `transitions` and `wordy`. For checks without a public list, such as `passive`, show the check details alone. Both views write plain text to standard output without reading a passage.

## Try a passage

```sh
printf '%s\n' 'The delay impacted sales.' 'We measured the impact on sales.' | writing check
```

Expected feedback

```text
Line 1: The delay impacted sales.

  Rule:        verb_banned
  Description: Words banned as verbs, caught by lemma and POS
  Match:       impacted
  Suggestion:  affect
  Penalty:     10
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

Use Python string slicing on the passage Slopometer just checked. Apply each nonempty suggestion literally at its original character offsets, working from the end of the passage backwards. This keeps earlier positions valid when a replacement changes length. Both operations use the same text in memory, so there is no file to reopen or verify with Exhash.

If two suggested replacements share even one character, skip both and report each as `CONFLICT`, regardless of penalty. Apply unrelated replacements as usual. Findings without a suggestion cannot cause a conflict. Preserve everything outside the replaced spans. If nothing applies, return the original input.

Only the draft goes to standard output, even when Slopometer downloads its English model on first use. The download notice goes to standard error alongside the edit report. Report each finding with its rule, match and status (`APPLIED`, `SKIPPED` for no suggestion or `CONFLICT` for overlapping replacements). Include the replacement when applied. If scoring fails, report the error on standard error and exit unsuccessfully without emitting a partial draft.

The [Tests workflow](../.github/workflows/test.yml) checks this behaviour before the full suite can populate the model cache. It runs on pull requests targeting `main` and pushes to `main`.

## Decisions and limits

The owner chose built-in descriptions only. This supersedes the earlier proposal to write lessons for every check. The example above illustrates expected behaviour in this specification. The tool does not supply worked examples or grammatical breakdowns. Learners can try contrasting sentences themselves.

The owner added `writing apply` to produce the draft described in the [intent](intent.md). This replaces the earlier proposal to leave every edit to the learner. `writing check` remains read-only. Literal substitutions can change tense or meaning. For example, “The delay impacted sales” becomes “The delay affect sales”. Slopometer gives that result zero penalties, so the learner still needs to review it.

The original design follows the project intent at `f80d2e8` and Anthropic Design skill at `c3289b9`. The examples use Slopometer 0.0.15 and spaCy 3.8.21 with the English medium model 3.8.0.
