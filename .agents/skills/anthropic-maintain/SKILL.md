---
name: anthropic-maintain
description: Investigate a service or delivery metric outside its expected range, triage an incident or turn operational evidence into new intent. Use for Anthropic’s Maintain stage.
---

# Close the loop

- Identify the affected service, metric, time window, baseline and detection rule. Use the monitoring system’s calculation. If no baseline exists, report the observation and missing comparison.
- Read the configured response tier. Examples include logging, read-only diagnosis and an approved runbook. A threshold alone grants no permission. Check the actual authorization before intervention.
- Compare the anomaly with recent releases and relevant changes. Separate evidence from suspected causes. Identify affected users, impact, uncertainty and the observation that would distinguish likely causes.
- Draft a new `intent.md` for triage with evidence, proposed outcome, affected systems, constraints and open questions. Keep raw logs and secrets out. Ask the owner to fix now, schedule or dismiss.
- Record the decision, intervention and recovery check. If dismissed, identify potential alert noise. After a fix, reproduce the triggering conditions safely with synthetic inputs. Propose a regression evaluation for the missed case.

Trial evidence when available: Time from detection to triage and which findings led to fixes.

[Anthropic, Maintain: closing the loop](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
