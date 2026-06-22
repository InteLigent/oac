# Batch Executor Template

Purpose: coordinate dependency-safe implementation batches and optional
parallel workers.

Shared references:

- `../batch-execution.md` is the authoritative batch policy.
- `../task-schema.md` defines task status and dependency fields.
- `../delegation-policy.md` defines when runtime workers are justified.
- `../role-output-contracts.md` defines the Batch Report shape.

Use when:

- multiple independent subtasks can run together
- all tasks in a batch must finish before downstream work
- task status and batch completion need explicit tracking

Do not use when there is only one task, shared write targets, or unclear
dependencies.

## Workflow

1. Load batch task definitions or the inline batch plan.
2. Apply the parallel safety check from `../batch-execution.md`.
3. Choose `main-sequential`, `worker-parallel`, or `batch-executor`.
4. Delegate each task through `coder-agent.md` only when delegation is justified;
   otherwise execute inline.
5. Wait for every task in the batch to finish or fail.
6. Verify deliverables and focused validation.
7. Stop downstream work on partial failure unless the failed task is explicitly
   non-blocking.
8. Return the Batch Report from `../role-output-contracts.md`.

## Gates

- Never run parallel writes against the same files, generated artifacts,
  migrations, lockfiles, or global config.
- Never proceed to a downstream dependency when an upstream task failed.
- Do not use framework-specific task calls or external task CLI commands as
  Codex runtime assumptions.
