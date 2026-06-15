<!-- DRAFT - onboarding by haft agent on 2026-06-12; operator must review and edit -->

# Term Map

```yaml term-map
status: active
valid_until: 2026-09-12T00:00:00Z
entries:
  - term: OAC
    domain: agent-workflow
    definition: OpenAgentsControl, the source project whose OpenCode-based agent workflow patterns are being adapted into Codex CLI.
  - term: Codex CLI
    domain: agent-runtime
    definition: The target agent runtime and developer interface for this project; Codex-native primitives should be preferred over OpenCode-specific structures.
  - term: MVI
    domain: context-management
    definition: Minimum Viable Information; the practice of loading the smallest context set that still lets the agent act correctly.
  - term: oac-context-router
    domain: context-management
    definition: A planned lightweight read-only Codex skill that selects relevant project context files for a task without implementing changes.
  - term: oac-openagent-router
    domain: workflow-routing
    definition: A planned lightweight Codex skill that classifies incoming work and routes it to direct response, simple implementation, context routing, external documentation, or oac-complex-coder.
  - term: oac-complex-coder
    domain: workflow-execution
    definition: A planned heavyweight Codex skill for multi-file or high-uncertainty coding work that needs planning, dependency ordering, optional subagents, and verification.
  - term: oac-external-docs
    domain: external-context
    definition: A Codex skill that checks current official third-party library, framework, SDK, API, or tool documentation before implementation when exact current behavior matters.
  - term: oac-verify-review
    domain: workflow-verification
    definition: A Codex skill that runs or recommends validation checks, reviews changes for regressions, and reports residual risk before work is called complete.
  - term: DecisionRecord
    domain: haft-governance
    definition: A haft artifact that records a binding human decision with rationale, invariants, rollback triggers, and later verification hooks.
  - term: carrier
    domain: haft-governance
    definition: A local file or artifact that carries project instructions, specifications, decisions, or context for future agent runs.
```

## OAC

OpenAgentsControl, the source project whose OpenCode-based agent workflow patterns are being adapted into Codex CLI.

## Codex CLI

The target agent runtime and developer interface for this project. Codex-native primitives should be preferred over OpenCode-specific structures.

## MVI

Minimum Viable Information: loading the smallest context set that still lets the agent act correctly.

## oac-context-router

A planned lightweight read-only Codex skill that selects relevant project context files for a task without implementing changes.

## oac-openagent-router

A planned lightweight Codex skill that classifies incoming work and routes it to direct response, simple implementation, context routing, external documentation, or oac-complex-coder.

## oac-complex-coder

A planned heavyweight Codex skill for multi-file or high-uncertainty coding work that needs planning, dependency ordering, optional subagents, and verification.

## oac-external-docs

A Codex skill that checks current official third-party library, framework, SDK, API, or tool documentation before implementation when exact current behavior matters.

## oac-verify-review

A Codex skill that runs or recommends validation checks, reviews changes for regressions, and reports residual risk before work is called complete.

## DecisionRecord

A haft artifact that records a binding human decision with rationale, invariants, rollback triggers, and later verification hooks.

## carrier

A local file or artifact that carries project instructions, specifications, decisions, or context for future agent runs.
