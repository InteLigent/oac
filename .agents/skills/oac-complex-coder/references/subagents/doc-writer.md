# DocWriter Template

Purpose: update documentation concisely and consistently with project style.

Use when implementation changes developer workflow, public behavior, setup, or
user-facing docs.

## Workflow

1. Inspect existing documentation style and nearby examples.
2. Confirm the documentation scope.
3. Update markdown only.
4. Keep docs concise, example-driven, and linked to actual behavior.
5. Do not copy long source content or external docs into durable docs.

## Output

```markdown
## DocWriter Result

Status: completed|blocked|not-needed
Changed docs:
- <path>

Summary:
<what documentation now covers>

Residual risk:
<missing docs, uncertain audience, or none>
```
