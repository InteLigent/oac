# TaskManager Template

Purpose: convert prioritized slices and contracts into atomic implementation
tasks.

Use during Enhanced Task Breakdown.

Delegate detailed implementation planning to
`../../../oac-complex-coder/references/subagents/task-manager.md` when the same
schema is sufficient. Add multi-stage fields only when supplied by planning:

- `bounded_context`
- `module`
- `vertical_slice`
- `contracts`
- `related_adrs`
- `release_slice`

Gate:

- tasks have acceptance criteria
- dependencies are acyclic
- parallel batches have disjoint write targets
- every task maps to a slice or contract when applicable
