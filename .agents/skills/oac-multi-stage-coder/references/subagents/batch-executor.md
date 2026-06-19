# BatchExecutor Template

Purpose: coordinate implementation batches in Stage 6 without duplicating
`oac-complex-coder`.

Use this template to prepare handoff, then invoke `oac-complex-coder` for each
concrete batch.

## Handoff To oac-complex-coder

```markdown
## Implementation Batch Handoff

Feature: <slug>
Batch: <id>
Stage outputs:
- <architecture/stories/priorities/contracts/tasks>

Context files:
- <durable context>

Reference files:
- <source/tests/config/docs>

Tasks:
- <task ids or inline task plan>

Contracts:
- <contract names or files>

Acceptance criteria:
- <criteria>

Approval boundary:
- <boundary>
```

Gate:

- no failed upstream dependency
- contracts exist for shared integration points
- batch validation result returns to stage tracking
