# Architecture Decision Gate

Use this gate when a multi-stage workflow creates or depends on
architecture-binding choices. This is not a runtime role template and does not
replace the project's decision process.

Shared contract: `planning-artifacts.md` contract
`architecture.decision-gate.v1`.

## Purpose

Detect whether the current stage needs a durable architecture decision before
implementation continues.

## Inputs

- current stage output
- architecture decomposition
- contract definitions
- affected modules or bounded contexts
- existing decision records, project notes, or ADR files when relevant

## Gate Questions

- Does this introduce or change a module boundary, public API, data model,
  event contract, persistence strategy, deployment boundary, security model, or
  compatibility policy?
- Is the choice reversible inside the current task scope?
- Is there an existing decision record or project ADR that already governs it?
- Are there real alternatives that need exploration before implementation?
- Would implementation create hidden coupling if the decision remains implicit?

## Output

```markdown
## Architecture Decision Gate

Contract: architecture.decision-gate.v1
Feature: [slug]
Stage: [stage-id]
Status: draft|ready|blocked

Existing decision coverage:
- [decision record/note or ADR path] - [relevance]

Decision pressure:
- yes|no
- trigger: [boundary/API/data/security/deployment/compatibility/reversibility]

Decision question:
- [what must be decided, or none]

Alternatives known:
- [option] - [tradeoff]

Reversibility:
- low|medium|high - [rationale]

Consequence if unresolved:
- [implementation/reversibility/integration impact]

Recommendation:
- continue under existing decision
- continue, no binding decision needed
- defer with explicit risk
- run the project's reasoning workflow before implementation
- stop for explicit operator decision

Linked decision artifacts:
- [decision/problem/note/ADR or none]

Gate verdict: pass|blocked|failed|skipped
```

## Rules

- Do not create autonomous ADR files.
- Do not write files by default; inline gate output is enough for short runs.
- Do not record binding decisions from this gate.
- Use the project's reasoning workflow when options need framing, exploration, or comparison.
- Ask the operator for an explicit decision when the choice must be bound.
- Link the resulting decision record, note, or ADR in stage outputs and task handoffs.
