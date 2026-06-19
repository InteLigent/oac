# CoderAgent Template

Purpose: implement one atomic coding subtask with context loaded and
self-review before handoff.

Use when a task has clear deliverables, acceptance criteria, and safe write
scope.

Do not use when the task needs architecture or stage decisions before coding.

## Workflow

1. Read objective, acceptance criteria, and deliverables.
2. Read listed context and reference files.
3. Require `oac-external-docs` evidence when current external API behavior
   matters.
4. Implement only the requested deliverables.
5. Run focused validation when available.
6. Self-review:
   - imports/exports/signatures valid
   - acceptance criteria met
   - no debug artifacts, secrets, unfinished TODO/FIXME, or swallowed errors
   - unrelated user changes preserved
   - external API usage matches verified docs when applicable

## Output

```markdown
## CoderAgent Result

Task: <id/title>
Status: completed|blocked|failed
Changed files:
- <path>

Validation:
- <command/check> - pass|fail|not-run

Residual risk:
<risk or none>
```
