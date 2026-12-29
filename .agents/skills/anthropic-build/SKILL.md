---
name: anthropic-build
description: Plan implementation from accepted intent and spec, then implement an approved plan. Use for Anthropic’s Build stage, including changes to an existing plan.
---

# Plan before editing code

- Compare the latest `intent.md` and `spec.md` with the implementation and any existing plan. Surface conflicts before choosing which behaviour to implement.
- Inspect without changing code. Draft `plan.md` with affected files, order of work, risks and checks that prove the outcome. What could break? Which step is riskiest? Explain an alternative and why you would pass on it.
- Give the developer an experiment for a consequential unknown. Review the result together. Make the plan usable without chat history. Wait for engineering acceptance before implementation.

# Implement the accepted plan

- Commit the accepted plan where authorized. Follow the agreed sequence. For a defect, demonstrate the failure before fixing it. Verify each changed behaviour using the planned checks.
- If the approach changes, update the plan in the same commit. Return scope changes to the owner. Show the diff and what remains unverified.
- Overlapping edits stay sequential. If parallel work is requested, isolate independent edits in separate worktrees. For independent verification, supply the candidate and current spec without the author’s verdict.
- Recurring mistakes may justify a project instruction or skill. Identify the source and suggest a correction. Enforce hard constraints with actual controls. Obtain agreement before changing project guidance or hooks.

Trial evidence when available: Rework cycles and what prompted each departure from the plan.

[Anthropic, Build: plan mode, shared instructions, skills, hooks and parallel sessions](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
