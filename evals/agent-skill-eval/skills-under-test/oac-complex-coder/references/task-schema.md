# Task Schema Reference

Use task JSON only for resumable, multi-batch, or delegated complex work. Keep
inline plans for smaller complex tasks.

Default path:

`.tmp/tasks/{feature}/`

This schema defines lightweight task files for resumable Codex work. It keeps
the contract fields needed for coordination without requiring an external task
CLI.

## Context Reference Format

`context_files`, `reference_files`, and `external_context` may contain either
strings or scoped objects.

```json
".oac/context/project/README.md"
```

```json
{
  "path": ".oac/context/project/README.md",
  "lines": "12-40",
  "reason": "project workflow context"
}
```

Rules:

- Use strings for short files that should be read completely.
- Use objects for large files when a specific section is enough.
- `path` is required for objects.
- `lines` is optional and uses `start-end` or comma-separated ranges.
- `reason` explains why the reference belongs to this task.
- For `external_context`, prefer objects when package/version/fetched/source
  metadata helps preserve no-refetch handoff semantics.

## External Context Format

Use `external_context` only for temporary external documentation evidence
returned by `oac-external-docs`. Keep it separate from durable project context
and source references.

```json
{
  "path": ".tmp/external-context/@tanstack__react-query/next-app-router-hydration.md",
  "package": "@tanstack/react-query",
  "version": "^5.0.0",
  "topic": "next-app-router-hydration",
  "fetched": "ISO timestamp",
  "source": "ctx7|official-docs|package-docs|release-notes|source-docs",
  "official_docs": "https://tanstack.com/query/latest",
  "read_only": true,
  "no_refetch": "Reuse this evidence unless task scope, package version, topic, or freshness changes."
}
```

## Feature Task

```json
{
  "id": "feature-slug",
  "name": "Feature Name",
  "status": "active",
  "objective": "One-line objective",
  "context_files": ["standards/context paths only"],
  "reference_files": ["source/test/config paths only"],
  "external_context": ["temporary external docs evidence paths only"],
  "exit_criteria": ["observable criteria"],
  "subtask_count": 0,
  "completed_count": 0,
  "created_at": "ISO timestamp",
  "updated_at": "ISO timestamp"
}
```

## Subtask

```json
{
  "id": "feature-slug-01",
  "seq": "01",
  "title": "Atomic subtask title",
  "status": "pending",
  "depends_on": [],
  "parallel": false,
  "suggested_agent": "main-codex|coder-agent|test-engineer|doc-writer",
  "agent_id": null,
  "context_files": ["standards/context paths only"],
  "reference_files": ["source/test/config paths only"],
  "external_context": ["temporary external docs evidence paths only"],
  "acceptance_criteria": ["criterion"],
  "deliverables": ["file or behavior"],
  "validation": ["command or check"],
  "started_at": null,
  "completed_at": null,
  "completion_summary": null,
  "blocked_reason": null
}
```

## Status Semantics

- `pending`: created, dependencies or execution not started.
- `in_progress`: a worker or the main Codex agent is actively handling it.
- `completed`: acceptance criteria and required validation are satisfied or
  explicitly marked not applicable.
- `blocked`: cannot proceed without operator input, missing context, failed
  upstream dependency, or approval beyond the current scope.
- `failed`: attempted and did not satisfy acceptance criteria.
- `skipped`: intentionally omitted with a reason.

`suggested_agent` is a planning recommendation. `agent_id` records who actually
picked up the task, for example `main-codex`, `coder-agent`, `test-engineer`,
or `doc-writer`.

## Enhanced Fields

Use only when supplied by multi-stage planning:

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

## Rules

- `context_files` are standards and durable guidance only.
- `reference_files` are source, test, config, or docs to inspect.
- `external_context` is optional and contains `.tmp/external-context/**`
  manifest/note paths plus metadata from `oac-external-docs`; do not place
  these paths in `context_files` or `reference_files`.
- Keep context and reference arrays precise; each subtask should receive only
  the files it needs.
- Mark `parallel: true` only for dependency-free tasks with disjoint write targets.
- Use binary acceptance criteria: each item should be pass, fail, blocked, or
  not applicable.
- Each subtask should be small enough for one focused implementation pass.
- Do not introduce task files just to add process ceremony.
- Do not require an external task CLI. If status tracking is useful, update
  these JSON fields directly or keep progress in the plan.
