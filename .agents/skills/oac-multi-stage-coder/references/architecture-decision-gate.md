# Architecture Decision Gate

Use this gate when a multi-stage workflow creates or depends on
architecture-binding choices. This is not a runtime role template and does not
replace haft.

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
- existing haft decisions, notes, or project ADR files when relevant

## Gate Questions

- Does this introduce or change a module boundary, public API, data model,
  event contract, persistence strategy, deployment boundary, security model, or
  compatibility policy?
- Is the choice reversible inside the current task scope?
- Is there an existing haft decision or project ADR that already governs it?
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
- [haft decision/note or ADR path] - [relevance]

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
- run h-reason before implementation
- stop for manual $h-decide

Linked haft artifacts:
- [prob/dec/note or none]

Gate verdict: pass|blocked|failed|skipped
```

## Rules

- Do not create autonomous ADR files.
- Do not write files by default; inline gate output is enough for short runs.
- Do not record binding decisions from this gate.
- Use `h-reason` when options need framing, exploration, or comparison.
- Use manual `$h-decide` when the operator is ready to bind the choice.
- Link the resulting haft decision or note in stage outputs and task handoffs.
