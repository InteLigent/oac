# Task Schema Reference

Use task JSON only for resumable, multi-batch, or delegated complex work. Keep
inline plans for smaller complex tasks.

Default path:

`.tmp/tasks/{feature}/`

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
  "created_at": "ISO timestamp"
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
  "context_files": ["standards/context paths only"],
  "reference_files": ["source/test/config paths only"],
  "acceptance_criteria": ["criterion"],
  "deliverables": ["file or behavior"]
}
```

## Enhanced Fields

Use only when supplied by multi-stage planning:

- `bounded_context`
- `module`
- `vertical_slice`
- `contracts`
- `related_adrs`
- `release_slice`
- `risk_notes`

## Rules

- `context_files` are standards and durable guidance only.
- `reference_files` are source, test, config, or docs to inspect.
- Mark `parallel: true` only for dependency-free tasks with disjoint write targets.
- Do not introduce task files just to imitate OAC ceremony.
