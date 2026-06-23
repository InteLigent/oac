# Role Output Contracts

Use these output contracts for runtime role templates under
`references/subagents/`. Role files should point here instead of duplicating
large report shapes.

## Missing Information

Use when safe execution or planning is blocked by missing context, scope, or
approval.

```markdown
## Missing Information

- <what is missing>
- <why it matters>

## Suggested Prompt

Provide:
- Objective
- Scope boundaries
- Context files
- Reference files
- Deliverables
- Acceptance criteria
- Constraints or approval boundaries
```

## Role Result

Use for implementation, planning, and documentation roles unless a more specific
contract below applies.

```markdown
## <Role> Result

Task: <id/title>
Status: completed|blocked|failed|not-needed

Files read:
- <path>

Files changed:
- <path or none>

Validation:
- <command/check> - pass|fail|not-run

Summary:
<short completion summary>

Residual risk:
<risk, blocker, or none>
```

## Batch Report

```markdown
## Batch Report

Feature: <slug>
Batch: <id>
Mode: main-sequential|worker-parallel|batch-executor
Status: completed|partial-failure|blocked|failed

Tasks:
- <id> - completed|failed|blocked|skipped - <summary>

Validation:
- <command/check> - pass|fail|not-run

Next:
<next batch, retry, rollback, or blocker>
```

## Test Result

```markdown
## Test Engineer Result

Scope: <behavior/contract>
Status: pass|fail|blocked|not-run

Checks:
- <command/check> - pass|fail|not-run

Coverage:
- Positive path: covered|not-covered|not-applicable
- Negative path: covered|not-covered|not-applicable

Residual risk:
<what remains unverified>
```

## Review Findings

```markdown
## Code Review Findings

### High
- <file:line> <issue> <impact> <suggested fix>

### Medium
- <file:line> <issue> <impact> <suggested fix>

### Low
- <file:line> <issue> <impact> <suggested fix>

Open questions:
- <question or none>

Residual risk:
<risk or none>
```

If no issues are found, say that directly and list any validation gaps.

## Completion Summary

Keep completion summaries under 200 characters when they are written back into
task JSON. Longer rationale belongs in the role result, review notes, or final
handoff.
