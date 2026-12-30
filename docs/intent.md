# Practise writing with Slopometer

I started scoring my writing to spot AI slop. The numbers meant little to me until I saw which words triggered each penalty. Reading through [Slopometer’s checks](https://github.com/AnswerDotAI/slopometer) made me realise how rarely I think about the anatomy of a sentence anymore.

I built `writing` to help writers and AI assistants practise the same skill. Find the wording that triggered a check, work out what it does in the sentence and decide whether a change helps the reader.

## Start with a passage or a rule

Try a paragraph from an email, a blog post, a report or a guide. Run `writing check` to see each finding beside the original line. Edit the passage yourself or use `writing apply` for a first draft. Check the revision again. Each run starts with the text you supply.

You can also start with `writing rules` and pick a check to explore. Read its description, then write two sentences you expect the check to treat differently. Compare the [results](../README.md#check-a-passage) with your prediction.

## One word, two jobs

In “The delay impacted sales”, “the delay” is the subject, “impacted” is the verb and “sales” is the object. In “We measured the impact on sales”, “measured” is the verb. “Impact” is a noun. Slopometer’s `verb_banned` check flags the first use.

Slopometer suggests “affect”. Run `writing apply` and you get “The delay affect sales.” To keep the past tense, write “The delay affected sales.” Both versions pass the check.

A more useful revision might be “The delay cut sales.” That tells the reader which way sales moved. Use it only if you know sales fell because of the delay.
