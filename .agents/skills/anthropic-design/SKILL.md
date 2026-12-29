---
name: anthropic-design
description: Turn accepted intent into spec.md with observable requirements, design choices and unresolved conflicts. Use for Anthropic’s Design stage or a revised specification.
---

# Requirements and design

- Read the current `intent.md`, relevant code, project guidance and applicable skills. Check each unresolved question. Ask for missing constraints that could change the design.
- Trace a representative user action through the system. If a library choice matters, let the developer try a small example and interpret the result before choosing.
- Write `spec.md` beside the intent. Describe user-visible outcomes, acceptance examples, affected interfaces and data, constraints and why the design fits. Include failure behaviour where it affects a decision.
- Flag conflicting requirements first. Cite both sources and identify who can resolve the conflict. Give options and consequences. Carry open issues forward explicitly.
- Compare the spec with the intent. On revision, identify superseded examples and downstream changes. Record the decision and relevant guidance versions. Walk through concerns with the owner. Wait for their decision before build. Commit the accepted pair where authorized.

Trial evidence when available: Requirements revised after implementation planning began. Separate new requests from omissions.

[Anthropic, Design: Requirements and design](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
