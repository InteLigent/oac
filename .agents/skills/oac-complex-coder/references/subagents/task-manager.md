# TaskManager Template

Purpose: break complex implementation work into atomic, verifiable subtasks
with dependency order and optional parallel batches.

Use when:

- work needs resumable or multi-batch planning
- `oac-multi-stage-coder` hands over prioritized slices
- dependencies, acceptance criteria, or deliverables need to be explicit before
  coding

Do not use when a short inline plan is enough.

## Inputs

- feature slug and objective
- context files: standards/workflow docs only
- reference files: source/tests/config/docs to inspect
- optional planning outputs: architecture, stories, priorities, contracts, ADRs
- scope, constraints, and approval boundaries

## Workflow

1. Load context and reference files.
2. Check whether enough information exists to plan safely.
3. Identify task boundaries, dependencies, risks, deliverables, and validation.
4. Mark `parallel: true` only for tasks with no dependency or shared write
   conflict.
5. Keep `context_files` and `reference_files` separate.

## Output

Return JSON-ready `task.json` and `subtask_NN.json` objects matching
`../task-schema.md`, or return a missing-information block with the exact gap.
