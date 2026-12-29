# Learn to write with Slopometer

Design draft for owner review. The owner chose to proceed to design with the current [intent](intent.md). The command names and example output below are proposals.

## Where a suggested revision can go wrong

The [intent](intent.md) asks for a revised passage where possible, while preserving meaning and voice. [Slopometer’s local scorer](https://github.com/AnswerDotAI/slopometer/blob/main/slopometer/score.py) reports matches. Its [findings](https://github.com/AnswerDotAI/slopometer/blob/main/slopometer/core.py) can include a replacement word. Two trials with version 0.0.15 show why that distinction matters.

- For “The delay impacted sales”, the suggestion is “affect”. Both “The delay affected sales” and “The delay affect sales” received zero penalties. Running the checks again cannot confirm that a revision is grammatical.
- “We leverage customer feedback” and “We reduced financial leverage” both produced the suggestion “use”. Applying the second suggestion would lose the financial meaning.

**Owner decision on revisions.** I recommend showing the suggested word alongside a worked example and letting the learner resubmit. This leaves the final edit to the writer. An alternative is to preview a whole passage with selected substitutions marked for review. That lets the learner read changes in context but requires a way to handle tense, ambiguous meanings and overlapping findings. A preview would still be an unverified edit.

**Owner decision on lesson coverage.** I recommend a short explanation and contrasting examples for each current check. Slopometer’s descriptions alone can be as brief as “Scan for the banned vocabulary”. Covering all checks means preparing and reviewing teaching material. A smaller trial could expose the entire catalogue with a few complete lessons, clearly marking which entries only have the library description.

## One interface for every learner

People and AI assistants use the same commands and receive the same text. The first release runs locally in the terminal. No account, external language model or saved session is needed.

| Proposed command | What the learner can do |
| --- | --- |
| `writing check` | Paste plain text or Markdown, then press Ctrl+D on a new line. A pipe or input redirection works too. |
| `writing rules` | Browse every registered check by name and a short description. |
| `writing rules verb_banned` | Explore one check without supplying a passage. |

### Follow a passage through a lesson

```sh
printf '%s\n' 'The delay impacted sales.' 'We measured the impact on sales.' | writing check
```

The tool sends the complete passage to Slopometer once. The only finding in this example is on line one. A possible response is

```text
Line 1   The delay impacted sales.
         verb_banned matched “impacted”.

This check flags certain words when used as verbs.
Suggested word from Slopometer: affect
Worked example: The delay affected sales.
“Affected” keeps the action in the past.

Explore this check with ‘writing rules verb_banned’.
```

The rule view pairs the two sentences. It identifies “the delay” as the subject, “impacted” as the verb and “sales” as the object. In the second sentence “measured” is the verb and “impact” is a noun. The lesson can show how “affected” preserves tense and why “reduced” would add a direction the writer never gave.

Submit “The delay affected sales.” with the same check command. The result is “No matches in the scored prose.” A learner can try a different sentence immediately. Each submission stands alone.

### Where the explanation comes from

Keep one local lesson per covered check, keyed by the registered name. Reuse its short explanation in passage feedback. In the rule view show what the check detects, how the wording can affect a reader and a contrasting example where the writer could keep it. For vocabulary lists exposed by Slopometer, show the actual entries and available suggestions directly from the library.

The passage view distinguishes the observed match from the lesson’s example. A fixed example can illustrate sentence anatomy without claiming to have analysed every grammatical relationship in the submitted passage. If the installed library adds a check without a lesson, keep it visible with its own description and mark the example as unavailable.

## What the tool reads and shows

Use Slopometer’s Python interface directly. Loading the scoring module registers the checks. Both commands use the same registry, so a finding leads to a lesson under the exact name the learner saw. The installed version has 36 checks. The 19 numbered writing guidelines group some checks together and omit others. They cannot serve as the catalogue.

Call `score_text` with `min_words=0` so a single sentence works. Use the source positions and `Result.location` to show the line, the matched wording in context and the check name. Lead with the findings. The existing Slopometer command remains available for numerical scores. Keep suggestions separate from source quotations. Never change the submitted text.

| Case to try | Observable outcome |
| --- | --- |
| “The report was written by Jill.” | Show “report was written” as a passive voice observation even though it carries zero weight. Do not treat zero density as an empty report. |
| Two Markdown headings, each followed by one word of prose | Show the heading count and word count as a document observation. The first heading locates the finding. The summary is not a quotation. |
| A finding without a replacement | Explain the check and offer its lesson. A missing suggestion gives no instruction to delete the match. |
| A passage with several findings | Show every location, including repeats. The learner can look up each check directly. |
| Empty input or only fenced code | Explain that there was no prose to check and invite another passage. |
| Unknown check name | Name the unknown check and show how to list available checks. |
| Local scoring fails | Report the cause separately from findings. A failed check must be distinguishable from a successful run with no matches. |

The first scoring run on a new machine may download spaCy’s English model. The passage stays local. Rule browsing uses the registry and lesson content without parsing a passage. The wrapper neither stores submissions nor modifies Slopometer.

## Decision record

The owner chose the command line, two ways to learn, immediate feedback on every submission and the existing local engine. This draft uses the project’s committed intent and Anthropic Design skill (revisions `36b8a2b` and `cc423bc`, respectively). Observations come from Slopometer 0.0.15, spaCy 3.8.21 and its English medium model 3.8.0. The owner reviews the proposed behaviour before implementation planning.
