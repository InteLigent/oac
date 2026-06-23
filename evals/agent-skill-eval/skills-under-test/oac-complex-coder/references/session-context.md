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

## External Docs
- <docs fetched/verified, dates, links, or none>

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
- Entries may use line-scoped objects from `task-schema.md` when only a section
  of a large file is relevant.
- Do not paste large source files into the session context.
- Do not persist external docs into durable project context.
- Leave `.tmp` artifacts temporary and mention them in the final report.
- Session context is a handoff aid, not a replacement for reading the current
  source files before editing.
