---
name: anthropic-deploy
description: Review a candidate for merge or prepare and verify an authorized release. Use for Anthropic’s Deploy stage. A review request grants no release authority.
---

# Review before merge

- Identify the candidate revision and diff. Read `REVIEW.md` if present, the accepted intent, spec, plan and check results. Compare actual behaviour with accepted decisions.
- Review logic and regressions, security and data exposure, then compliance with design and policy. Prioritize broken behaviour, leaks and violations. Cite location, consequence and reproduction. Separate minor suggestions.
- Record findings and resolutions against the candidate. Recheck changed lines after fixes. The code owner decides whether to merge. Report where integration stopped.

# Release after merge

- Identify the merged revision, build, target, release owner, required approvals, smoke check and tested rollback path. Inspect pipeline failures read-only first.
- Use existing scoped deployment tools and approval controls. Confirm the exact external action before publishing, merging, deploying or rolling back. Missing approval or tooling: name the gap and stop at preparation.
- Verify the running build and agreed behaviour in the target environment. Report deployment status separately from merge status. On failure, present the evidence and recovery options to the operator.

Trial evidence when available: Review and approval wait times, escaped defects and recovery time.

[Anthropic, Deploy: review, approval gates and pipeline integration](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
