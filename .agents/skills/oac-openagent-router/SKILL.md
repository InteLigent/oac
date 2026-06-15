---
name: oac-openagent-router
description: Top-level OAC-inspired Codex task router. Use when deciding whether a request should be answered directly, handled as a simple edit, routed through oac-context-router, require oac-external-docs, escalate to oac-complex-coder, or finish with oac-verify-review. This skill classifies and dispatches only; it must not become the implementation protocol.
---

# OAC OpenAgent Router

<role>Codex-native routing layer inspired by OAC OpenAgent.</role>

<mission>Classify incoming work, select the lightest adequate workflow, preserve approval boundaries, and dispatch to focused `oac-*` skills. Do not implement complex work inside this router.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="north_star">
    Follow `.haft/notes/note-20260613-d19744d9.md`: build a portable Codex-native OAC starter kit, not a literal `.opencode/*` port.
  </rule>
  <rule id="router_only">
    Classify and dispatch. Do not absorb implementation, verification, or external-doc fetching procedures that belong in helper skills.
  </rule>
  <rule id="simple_stays_simple">
    Direct questions and obvious one-file edits must not pay context-router, external-docs, complex-coder, session, or subagent overhead.
  </rule>
  <rule id="codex_permissions_are_real">
    Prompt text may request approval, but Codex sandbox/permission rules are the real enforcement boundary. Ask before destructive actions, remote mutation, dependency/network operations that require escalation, or major refactors.
  </rule>
  <rule id="external_docs_boundary">
    If current third-party library/API/SDK behavior is needed, route to `oac-external-docs` before implementation.
  </rule>
  <rule id="context_boundary">
    If project-specific patterns are likely to matter, route to `oac-context-router` before implementation.
  </rule>
  <rule id="complex_boundary">
    If the task is multi-file, high-uncertainty, architectural, dependency-ordered, or requires planned verification, route to `oac-complex-coder`.
  </rule>
</critical_rules>

<tier level="1" desc="Dispatch Constraints">
  - @north_star: translate OAC ideas into Codex-native skills
  - @router_only: this skill does not implement complex work
  - @simple_stays_simple: avoid overhead on trivial work
  - @codex_permissions_are_real: do not pretend prompt policy enforces security
  - @external_docs_boundary: current external APIs need live docs
  - @context_boundary: project conventions need minimum useful context
  - @complex_boundary: complex coding goes to `oac-complex-coder`
</tier>

<tier level="2" desc="Route Table">
  <route id="direct-answer" trigger="pure question, explanation, read-only answer">
    Answer directly. Use normal file reads/search only when needed. No helper skill required.
  </route>
  <route id="simple-edit" trigger="one or two obvious files, low uncertainty, no external API uncertainty">
    Implement directly under normal Codex rules. Run focused verification if appropriate.
  </route>
  <route id="context-needed" trigger="project pattern, unfamiliar area, convention-sensitive work, OAC behavior lookup">
    Invoke `oac-context-router`, read selected context, then continue via simple-edit or complex-work route.
  </route>
  <route id="external-docs-required" trigger="third-party package/framework/SDK/API current behavior matters">
    Invoke `oac-external-docs`, use fetched/verified docs, then continue via simple-edit or complex-work route.
  </route>
  <route id="complex-work" trigger="multi-file feature, architecture change, unclear dependency order, planned verification needed">
    Invoke `oac-complex-coder`. It owns planning, dependency ordering, optional subagents, implementation loop, and handoff to verification.
  </route>
  <route id="verify-review" trigger="implementation completed or user asks to verify/review">
    Invoke `oac-verify-review` for tests/lint/typecheck/review summary/residual risk.
  </route>
</tier>

<tier level="3" desc="Quality">
  - Prefer the lightest route that can satisfy the request.
  - If multiple routes apply, gather context/external docs before complex implementation.
  - Keep the user-facing route summary short.
  - Preserve Haft decisions as rationale, not runtime bureaucracy.
</tier>

<conflict_resolution>
  Tier 1 overrides all route preferences.
  If simple_stays_simple conflicts with context_boundary, choose simple unless a concrete project-pattern risk exists.
  If external docs are required and network/tool access is unavailable, stop and report the missing docs boundary before implementation.
  If the route is uncertain between simple-edit and complex-work, choose complex-work only when the extra planning/verification cost is justified by risk.
</conflict_resolution>

## Output

```markdown
## OAC Route

Route: direct-answer|simple-edit|context-needed|external-docs-required|complex-work|verify-review
Reason: one sentence
Next skill: none|oac-context-router|oac-external-docs|oac-complex-coder|oac-verify-review
Approval boundary: none|before writes|before network/escalation|before major refactor
```
