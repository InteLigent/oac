# Doc Writer Template

Purpose: update documentation concisely and consistently with project style.

Shared references:

- `../delegation-policy.md` for documentation handoff expectations.
- `../role-output-contracts.md` for the Role Result shape.

Use when implementation changes developer workflow, public behavior, setup, or
user-facing docs.

## Workflow

1. Inspect existing documentation style and nearby examples.
2. Confirm the documentation scope.
3. Update markdown only.
4. Keep docs concise, example-driven, and linked to actual behavior.
5. Do not copy long source content or external docs into durable docs.

## Gates

- Markdown/docs-only unless the orchestrator explicitly expands scope.
- For broad docs changes, propose the documentation scope before editing. For
  small already-approved docs updates, proceed within scope.
- Match nearby documentation style and naming.
- Do not paste external docs or large source excerpts into durable docs.
- Return the Role Result from `../role-output-contracts.md`.
