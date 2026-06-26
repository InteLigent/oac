# Task Manager Template

Purpose: break complex implementation work into atomic, verifiable subtasks
with dependency order and optional parallel batches.

Shared references:

- `../task-schema.md` for task JSON fields, status semantics, enhanced fields,
  and line-scoped context references.
- `../batch-execution.md` for dependency graph and parallel batch rules.
- `../role-output-contracts.md` for Missing Information and Role Result output.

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
- external context: temporary `.tmp/external-context/**` evidence paths and
  metadata from `oac-external-docs`, when third-party behavior is critical
- optional planning outputs: architecture, stories, priorities, contracts, ADRs
- scope, constraints, and approval boundaries

## Workflow

1. Load context and reference files. If context is missing or unclear, stop and
   return Missing Information instead of inventing subtasks.
2. Check whether enough information exists to plan safely.
3. Identify task boundaries, dependencies, risks, deliverables, and validation.
4. Create atomic subtasks with binary acceptance criteria and explicit
   deliverables.
5. Mark `parallel: true` only for tasks with no dependency or shared write
   conflict.
6. Add enhanced fields only when supplied by multi-stage planning or explicit
   source evidence:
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
7. Use line-scoped context references when a large file has only one relevant
   section.

## Gates

- Do not mix standards/workflow docs into `reference_files`.
- Do not mix source/test/config files into `context_files`.
- Do not mix `.tmp/external-context/**` evidence into `context_files` or
  `reference_files`; keep it in `external_context`.
- Do not create `.tmp/sessions/**`; session context belongs to the orchestrator.
- Do not depend on an external task CLI. Status can be tracked directly in
  JSON or in the current plan.
- Do not mark shared write targets as parallel-safe.

## Output

Return JSON-ready `task.json` and `subtask_NN.json` objects matching
`../task-schema.md`, or return the Missing Information block from
`../role-output-contracts.md` with the exact gap.
