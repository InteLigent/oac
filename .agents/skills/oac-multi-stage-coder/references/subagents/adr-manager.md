# ADRManager Template

Purpose: identify architecture decisions that need durable recording or must be
respected by implementation.

Use when a multi-stage workflow creates or depends on architecture-binding
choices.

## Output

```markdown
## ADR Review

Existing ADRs:
- <path/id> - <relevance>

New ADR needed:
- yes|no

Decision pressure:
- <what is being decided>

Consequences:
- <implementation/reversibility impact>

Recommendation:
- <record via haft/ADR, defer, or no action>
```

Do not create binding decisions without the operator's explicit decision step.
