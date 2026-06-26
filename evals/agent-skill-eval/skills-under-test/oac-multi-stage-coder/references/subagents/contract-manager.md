# Contract Manager Template

Purpose: define interfaces and integration contracts before implementation
batches run in parallel.

Use during Contract Definition.

## Shared References

- `../planning-artifacts.md` contract `contract.definition.v1`
- `../architecture-decision-gate.md` when contracts bind architecture

## Use When

- Parallel implementation depends on stable boundaries.
- A public API, internal interface, event, schema, data model, or compatibility
  rule must be agreed before coding.
- Frontend/backend, producer/consumer, or cross-module work can proceed
  independently only with a contract.

Skip when implementation is sequential and local boundaries are already clear.

## Inputs

- architecture analysis and integration points
- prioritized scope and task/batch needs
- existing API/data/interface patterns
- security, compatibility, and migration constraints
- current third-party docs from `oac-external-docs` as read-only
  `external_context` paths when external API behavior is
  implementation-critical

## Output Contract

Produce `contract.definition.v1` as structured Markdown or a JSON-ready object.
Persist to `.tmp` only when it improves handoff or resumability.

```markdown
## Contracts

Contract: contract.definition.v1
Feature: [slug]
Status: draft|ready|blocked

Contracts:
- id: [contract-id]
  type: interface|api|event|schema|data-shape|compatibility-rule
  producer: [component]
  consumer: [component]
  purpose: [why this boundary exists]
  shape: [interface, endpoint, event, schema, or data shape]
  compatibility:
  - [versioning/migration/backward-compat constraint]
  validation:
  - [typecheck/test/contract test/manual check]
  parallel_boundaries:
  - [task/batch that can proceed under this contract]

Decision gate:
- needed: yes|no
- artifact: [architecture.decision-gate.v1 summary or link]

Gate verdict: pass|blocked|failed|skipped
```

## Rules

- Contracts must match architecture boundaries.
- Parallel implementation depends on stable contracts.
- OpenAPI is useful only for HTTP API contracts where the project uses it; do
  not force OpenAPI onto internal interfaces, events, or data shapes.
- Architecture-binding contract changes go through the architecture decision
  gate and, when needed, the project's explicit reasoning/decision process.

## Role-Specific Gate

- Every implementation-critical integration point has a contract or explicit
  no-contract reason.
- Producer and consumer are identified.
- Validation strategy is visible before Stage 6.
- Contract scope is stable enough for `oac-complex-coder` batches.
