# Session Context Reference

Use session context only when it improves coordination, resumability, or handoff
between runtime roles. Do not create session files for simple bounded work.

Default path:

`.tmp/sessions/{YYYY-MM-DD}-{task-slug}/context.md`

## Required Sections

```markdown
# Task Context: <Task Name>

Session ID: <YYYY-MM-DD-task-slug>
Created: <ISO timestamp>
Status: in_progress

## Current Request
<operator request>

## Context Files
- <durable standards/workflow docs only>

## Reference Files
- <source/test/config/docs to inspect>

## External Context Fetched
- <.tmp/external-context/.manifest.json and note paths, fetched dates, source links, package/version, read-only/no-refetch instruction, or none>

## Components
- <component or work unit>

## Constraints
- <scope, compatibility, security, approval boundaries>

## Exit Criteria
- [ ] <observable criterion>
```

## Rules

- `Context Files` are durable guidance and standards only.
- `Reference Files` are source material only.
- `External Context Fetched` is temporary docs evidence from
  `.tmp/external-context/**`; include confirmed paths, fetched dates, source
  links, package/version, and the read-only/no-refetch instruction.
- Entries may use line-scoped objects from `task-schema.md` when only a section
  of a large file is relevant.
- Do not paste large source files into the session context.
- Do not persist external docs into durable project context or edit external
  evidence notes as implementation state. Refresh by running `oac-external-docs`
  again when scope, version, topic, or freshness changes.
- Leave `.tmp` artifacts temporary and mention them in the final report.
- Session context is a handoff aid, not a replacement for reading the current
  source files before editing.
