# Batch Execution Reference

Execute dependency-safe batches in order. Parallelize only inside a batch when
the file and dependency graph is safe.

## Batch Construction

1. Read all subtasks or the inline task plan.
2. Build a dependency graph from `depends_on`.
3. Find tasks with all dependencies satisfied.
4. Group parallel-safe tasks by disjoint write targets.
5. Keep shared-file tasks sequential.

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

## Gate

Do not start a downstream batch until:

- all upstream tasks are completed or explicitly skipped with reason
- focused validation passed or the gap is reported
- integration assumptions are still valid
- no failed task blocks the dependency chain

## Failure Handling

On failure:

1. Stop the current batch.
2. Report completed, failed, and blocked tasks.
3. Fix only within approved scope.
4. Rebuild the dependency graph before continuing.
