# Task Schema Reference

Use task JSON only for resumable, multi-batch, or delegated complex work. Keep
inline plans for smaller complex tasks.

Default path:

`.tmp/tasks/{feature}/`

This schema is a Codex-native translation of OAC TaskManager task files. It
keeps the useful contract fields and drops OpenCode-specific task CLI
assumptions.

## Context Reference Format

`context_files` and `reference_files` may contain either strings or scoped
objects.

```json
".agents/context/project/README.md"
```

```json
{
  "path": ".agents/context/project/README.md",
  "lines": "12-40",
  "reason": "OAC porting source anchors"
}
```

Rules:

- Use strings for short files that should be read completely.
- Use objects for large files when a specific section is enough.
- `path` is required for objects.
- `lines` is optional and uses `start-end` or comma-separated ranges.
- `reason` explains why the reference belongs to this task.

## Feature Task

```json
{
  "id": "feature-slug",
  "name": "Feature Name",
  "status": "active",
  "objective": "One-line objective",
  "context_files": ["standards/context paths only"],
  "reference_files": ["source/test/config paths only"],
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
- Keep context and reference arrays precise; each subtask should receive only
  the files it needs.
- Mark `parallel: true` only for dependency-free tasks with disjoint write targets.
- Use binary acceptance criteria: each item should be pass, fail, blocked, or
  not applicable.
- Each subtask should be small enough for one focused implementation pass.
- Do not introduce task files just to imitate OAC ceremony.
- Do not require OpenCode task CLI commands. If status tracking is useful,
  update these JSON fields directly or keep progress in the plan.
