# BatchExecutor Template

Purpose: coordinate dependency-safe implementation batches and optional
parallel workers.

Use when:

- multiple independent subtasks can run together
- all tasks in a batch must finish before downstream work
- task status and batch completion need explicit tracking

Do not use when there is only one task, shared write targets, or unclear
dependencies.

## Workflow

1. Load batch task definitions.
2. Validate no interdependencies inside the batch.
3. Verify no shared deliverables or shared write targets.
4. Choose sequential or parallel execution.
5. Delegate each task through `coder-agent.md` or execute inline.
6. Wait for every task in the batch to finish.
7. Verify deliverables and focused validation.
8. Report completed, failed, and blocked tasks.

## Output

```markdown
## Batch Report

Feature: <slug>
Batch: <number>
Mode: sequential|parallel
Status: completed|partial-failure|blocked

Tasks:
- <id> - completed|failed|blocked - <summary>

Validation:
- <command/check> - pass|fail|not-run

Next:
<next batch or blocker>
```
