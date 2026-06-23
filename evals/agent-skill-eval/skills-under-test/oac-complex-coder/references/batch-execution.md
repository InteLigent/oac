# Batch Execution Reference

Execute dependency-safe batches in order. Parallelize only inside a batch when
the file and dependency graph is safe.

This is the shared policy for grouped execution. `subagents/batch-executor.md`
is only a thin role wrapper around this reference.

## Batch Construction

1. Read all subtasks or the inline task plan.
2. Build a dependency graph from `depends_on`.
3. Find tasks with all dependencies satisfied.
4. Group parallel-safe tasks by disjoint write targets.
5. Keep shared-file tasks sequential.
6. Put validation or documentation tasks after the implementation tasks they
   depend on.

Example:

```text
Batch 1: 01, 02 (parallel-safe, no deps)
Batch 2: 03 (depends on 01 and 02)
Batch 3: 04 (validation/docs)
```

## Execution Modes

- `main-sequential`: default for shared files or uncertain boundaries.
- `worker-parallel`: 2-4 independent tasks with disjoint files.
- `batch-executor`: 5+ independent tasks or long coordination, only when
  runtime subagents are available and prompts can be tightly scoped.

Prefer sequential execution when the dependency graph or write targets are
unclear. Parallelism is an optimization, not a default.

## Parallel Safety Check

Before any `worker-parallel` or `batch-executor` run, verify:

- no task depends on another task in the same batch
- every task has enough context, reference files, deliverables, and acceptance
  criteria
- write targets, generated files, migrations, lockfiles, and global config do
  not overlap
- validation commands can run without racing on the same artifacts
- upstream tasks are completed or intentionally skipped with reason

If any check fails, split the batch or run it sequentially.

## Gate

Do not start a downstream batch until:

- all upstream tasks are completed or explicitly skipped with reason
- focused validation passed or the gap is reported
- integration assumptions are still valid
- no failed task blocks the dependency chain
- batch status is recorded in the plan, task JSON, or final handoff

## Failure Handling

On failure:

1. Stop the current batch.
2. Report completed, failed, and blocked tasks.
3. Fix only within approved scope.
4. Rebuild the dependency graph before continuing.

Do not start downstream work after a partial failure unless the failed task is
explicitly non-blocking and that decision is recorded.

## Batch Report

Use `role-output-contracts.md#batch-report` for the report shape. Include:

- feature and batch id
- execution mode
- each task status
- validation pass, fail, or not-run
- next batch, retry path, or blocker
