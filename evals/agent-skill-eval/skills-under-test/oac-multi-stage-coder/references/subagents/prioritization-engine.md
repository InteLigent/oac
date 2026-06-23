# Prioritization Engine Template

Purpose: sequence vertical slices by value, risk, dependency order, and critical
path.

Use during Prioritization.

## Shared References

- `../planning-artifacts.md` contract `prioritization.plan.v1`
- `story.map.v1` output from Stage 2

## Use When

- Multiple slices compete for current scope.
- Dependencies, risk, or critical path affect implementation order.
- MVP/current-scope versus deferred-scope needs to be explicit.

Skip formal scoring when the current scope is obvious and the risk is low.

## Inputs

- story map or slice list
- architecture constraints and dependency edges
- business/user/context signals when available
- effort confidence or uncertainty notes

## Output Contract

Produce `prioritization.plan.v1` as structured Markdown or a JSON-ready object.
Persist to `.tmp` only when it improves handoff or resumability.

```markdown
## Prioritized Scope

Contract: prioritization.plan.v1
Feature: [slug]
Status: draft|ready|blocked

Current scope:
- [slice/task] - [why now]

Deferred scope:
- [slice/task] - [why deferred]

Critical path:
- [dependency chain]

Parallel candidates:
- [slice/task] - [why safe]

Scoring:
- framework: none|simple|RICE|WSJF
  item: [slice/story]
  score: [value or none]
  justification: [why this score/order is defensible]

Risks:
- [risk and mitigation]

Gate verdict: pass|blocked|failed|skipped
```

Scores such as RICE or WSJF are optional. Do not invent precision when simple
ordering is enough.

## Role-Specific Gate

- Current scope and deferred scope are explicit.
- Critical path and dependency blockers are visible.
- Parallel candidates are justified by dependency and write-target safety.
- Numeric scoring is used only when the inputs justify it; otherwise use simple
  ordered rationale.
