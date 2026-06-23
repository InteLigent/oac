# Task Manager Template

Purpose: convert prioritized slices and contracts into atomic implementation
tasks.

Use during Enhanced Task Breakdown.

Delegate detailed implementation planning to the complex-coder references when
the same schema is sufficient:

- `../planning-artifacts.md` contract `task.breakdown.v1`
- `../../../oac-complex-coder/references/task-schema.md`
- `../../../oac-complex-coder/references/batch-execution.md`
- `../../../oac-complex-coder/references/subagents/task-manager.md`

This file adds only multi-stage-specific constraints. Add these fields only
when supplied by planning outputs or explicit source evidence:

- `bounded_context`
- `module`
- `vertical_slice`
- `contracts`
- `design_components`
- `related_adrs`
- `rice_score`
- `wsjf_score`
- `release_slice`
- `risk_notes`

Gate:

- tasks have acceptance criteria
- dependencies are acyclic
- parallel batches have disjoint write targets
- every task maps to a slice or contract when applicable
- output satisfies `task.breakdown.v1` inline or as an optional `.tmp` artifact
- no implementation loop is duplicated here; Stage 6 hands concrete batches to
  `oac-complex-coder`
