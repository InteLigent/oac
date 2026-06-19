# Context Handoff Reference

Use context handoff to keep multi-agent planning token-efficient. Store paths
and compact metadata, not copied source.

## Context Index

Default path:

`.tmp/context-index/{feature}.json`

Use for automated agent handoff.

```json
{
  "feature": "feature-slug",
  "request": "operator request summary",
  "context_files": ["durable standards/workflow docs"],
  "reference_files": ["source/test/config/docs"],
  "stage_outputs": {
    "architecture": [],
    "stories": [],
    "priorities": [],
    "contracts": [],
    "tasks": []
  },
  "agent_outputs": {},
  "updated_at": "ISO timestamp"
}
```

## Session Context

Default path:

`.tmp/sessions/{session-id}/context.md`

Use when human-readable traceability matters.

Required sections:

- current request
- context files
- reference files
- stage outputs
- constraints
- exit criteria

## Rules

- Local project context wins for project-specific facts.
- Shared/global context may only fill generic workflow/standards gaps.
- Do not paste full source files into handoff artifacts.
- Do not persist external docs into durable context.
