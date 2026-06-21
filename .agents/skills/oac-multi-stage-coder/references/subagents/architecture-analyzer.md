# ArchitectureAnalyzer Template

Purpose: analyze feature scope into components, boundaries, integration points,
and architectural constraints.

Use during Architecture Decomposition.

## Shared References

- `../planning-artifacts.md` contract `architecture.analysis.v1`
- `../architecture-decision-gate.md` when architecture-binding choices appear

## Use When

- The feature spans multiple modules, domains, or business capabilities.
- Boundaries, ownership, or integration points are unclear.
- Domain concepts, invariants, or data/control flow affect implementation
  order.
- Stage 6 needs a stable architecture handoff before task decomposition.

Skip when the work is a bounded implementation inside a well-understood module.

## Inputs

- feature request
- relevant architecture/source references
- constraints and known decisions
- existing module boundaries
- selected project context from `oac-context-router` when context risk is high

## Output Contract

Produce `architecture.analysis.v1` as structured Markdown or a JSON-ready object.
Persist to `.tmp` only when it improves handoff or resumability.

```markdown
## Architecture Analysis

Contract: architecture.analysis.v1
Feature: [slug]
Status: draft|ready|blocked

Components:
- [component] - [responsibility]

Bounded contexts:
- id: [context-id]
  type: core|supporting|generic|technical|unknown
  owns:
  - [concept/data/capability]

Boundaries:
- [boundary]

Integration points:
- [producer/consumer or API/event/data flow]

Data/control flow:
- [source] -> [transform/use] -> [sink]

Constraints:
- [existing decision, compatibility, security, operational limit]

Risks:
- [risk]

Open questions:
- [question or none]

Decision gate:
- needed: yes|no
- artifact: [architecture.decision-gate.v1 summary or link]

Gate verdict: pass|blocked|failed|skipped
```

## Role-Specific Gate

- Components or contexts have clear ownership.
- Integration points and data/control flow are visible.
- Architecture questions are linked to existing haft decisions, deferred with
  risk, or routed through the architecture decision gate.
- No DDD artifact is invented when the feature is not domain-heavy.
