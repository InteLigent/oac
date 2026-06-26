# Coder Agent Template

Purpose: implement one atomic coding subtask with context loaded and
self-review before handoff.

Shared references:

- `../task-schema.md` for subtask fields and status semantics.
- `../delegation-policy.md` for required handoff and approval boundaries.
- `../role-output-contracts.md` for the Role Result shape.

Use when a task has clear deliverables, acceptance criteria, and safe write
scope.

Do not use when the task needs architecture or stage decisions before coding.

## Workflow

1. Read objective, acceptance criteria, and deliverables.
2. Read listed context files, reference files, and external context evidence
   paths. If task context is incomplete for project patterns, ask the
   orchestrator to run `oac-context-router` or return Missing Information; do
   not guess.
3. If using task JSON, move status to `in_progress` with `agent_id` and
   `started_at` while preserving all other fields.
4. Require `oac-external-docs` evidence when current external API behavior
   matters. Reuse provided `external_context` unless task scope, package
   version, topic, or freshness changes.
5. Implement only the requested deliverables.
6. Run focused validation when available.
7. Self-review:
   - imports/exports/signatures valid
   - acceptance criteria met
   - no debug artifacts, secrets, unfinished TODO/FIXME, or swallowed errors
   - unrelated user changes preserved
   - external API usage matches verified docs when applicable
8. If using task JSON, mark `completed`, `blocked`, or `failed` with
   `completed_at`, `completion_summary`, or `blocked_reason`.

## Gates

- Execute one atomic task at a time.
- Do not reorder subtasks unless the orchestrator changes the dependency graph.
- Use provided context, and escalate to `oac-context-router` only when context
  risk remains.
- Treat `.tmp/external-context/**` files as read-only evidence; refresh through
  `oac-external-docs` instead of editing them.
- Return the Role Result from `../role-output-contracts.md`.
