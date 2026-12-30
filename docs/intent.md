# Learn to write with Slopometer

Draft for discussion

I want a small command-line tool that makes [Slopometer](https://github.com/AnswerDotAI/slopometer) easier to use for learning. I share the same goal as other writers and AI assistants. We want to understand how a sentence works and use that knowledge to write more clearly.

## Why I want this

I started by scoring passages to spot AI slop. The numbers meant little to me until I saw which words triggered each penalty. Reading through the long list of checks made me realise how rarely I think about the anatomy of a sentence anymore. I suspect my writing suffers for it.

## Two ways to learn

- **Practise with a passage.** Submit an example or a passage from a blog post, email, report or documentation. Get immediate feedback on the exact wording that triggered each check and why. Ideally, see a suggested revision of the passage alongside the feedback. Submit a revision at any time. Slopometer runs afresh on every submission.
- **Explore the rules.** Pick a check without having to supply a passage. Use examples to understand what the check catches, why it matters to a reader and when the original wording makes sense.

## A first lesson to try

In “The delay impacted sales”, the subject is “the delay”, the verb is “impacted” and the object is “sales”. Slopometer flags the verb and suggests “affect”. In “We measured the impact on sales”, “impact” is a noun. The same check leaves it alone.

Can the learner explain why only the first sentence triggered the check, use the past tense in “The delay affected sales” and recognise the distinction in a new example?

A useful revision makes the meaning clearer while preserving the writer’s voice. In [Answer.AI’s comparison](https://github.com/AnswerDotAI/slopometer/blob/main/ship/05_score.ipynb), a draft split into short sentences scored better than a clearer explanation. A lower score alone tells me little about what I learned.

## Scope and open question

The starting point is Slopometer’s existing local checks and rule descriptions. Neither way of learning requires a large language model.

How much of a suggested revision can we reliably produce from Slopometer’s local findings? Some checks offer no replacement. Even when a check suggests “affect”, a direct substitution would lose the past tense in “impacted”.
