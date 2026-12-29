---
name: anthropic-test
description: Verify a candidate against its specification or evaluate changes to agent behaviour. Use for Anthropic’s Test stage, including report-only verification.
---

# Verify the software

- Identify the exact candidate, including uncommitted changes. Derive expected observations from the accepted spec and plan before reading the implementer’s findings.
- Find the project’s repeatable check and healthy output. Run the changed path and the two nearest relevant flows through the interface users call. For visual work compare the rendered result with the agreed example.
- Report-only verification: leave files unchanged. For each mismatch give the input, expected and observed result, and reproduction command. Distinguish failed checks from missing evidence.
- Authorized bug fix: reproduce the intended failure first. Preserve the failing check separately in version control. Fix the implementation without weakening the check. Run it again and inspect the test diff.
- Show relevant command output or visual evidence, including limitations. A passing suite can miss the changed path.

# Evaluate the agent

- For a requested evaluation, pair representative tasks with accepted outcomes and independent checks. Include past incidents. Compare the same cases before and after guidance, hook or model changes.
- Report regressions by case. Keep agent scores separate from product verification. Hosted evaluations may cost money and send inputs to a provider. Confirm scope before running them.

Trial evidence when available: First-pass results and defects caught before release versus in use.

[Anthropic, Test: feedback loop and continuous evaluations](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
