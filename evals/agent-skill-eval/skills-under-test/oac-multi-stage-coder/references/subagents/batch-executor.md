# Batch Executor Template

Purpose: coordinate implementation batches in Stage 6 without duplicating
`oac-complex-coder`.

Use this template to prepare handoff, then invoke `oac-complex-coder` for each
concrete batch. Detailed batch policy lives in:

- `../planning-artifacts.md` contract `implementation.handoff.v1`
- `../../../oac-complex-coder/references/batch-execution.md`
- `../../../oac-complex-coder/references/delegation-policy.md`
- `../../../oac-complex-coder/references/role-output-contracts.md`

## Handoff To oac-complex-coder

```markdown
## Implementation Batch Handoff

Contract: implementation.handoff.v1
Feature: [slug]
Batch: [id]
Planning artifacts:
- [contract-id]: [path or inline summary]

Context files:
- [durable context]

Reference files:
- [source/tests/config/docs]

External context:
- [.tmp/external-context/.manifest.json and note paths with fetched dates,
  source links, package/version, and read-only/no-refetch instruction]

Tasks:
- [task ids or inline task plan]

Contracts:
- [contract names or files]

Acceptance criteria:
- [criteria]

Approval boundary:
- [boundary]
```

Gate:

- no failed upstream dependency
- contracts exist for shared integration points
- batch validation result returns to stage tracking
- no implementation loop is duplicated in multi-stage references
- partial failures stop downstream stages unless explicitly recorded as
  non-blocking
