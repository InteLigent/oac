# Project Instructions

## Scope

This repository is a Codex-native starter kit that ports the useful parts of OpenAgentsControl into portable Codex primitives. Do not copy `.opencode/*` layout or OpenCode-specific permission assumptions 1:1.

Primary source reference for OAC behavior:

`/Users/vaceslav/Projects/opencode/OpenAgentsControl`

## North Star

Follow `.haft/notes/note-20260613-d19744d9.md` before expanding the skill set. Build practical coding workflow reuse: stable context, controlled planning, explicit approval boundaries, and verification.

## Skill Namespace

All OAC-derived local skills use the `oac-` prefix:

- `oac-openagent-router`
- `oac-context-router`
- `oac-complex-coder`
- `oac-external-docs`
- `oac-verify-review`

## Workflow Boundaries

- `oac-openagent-router` classifies and dispatches only.
- `oac-context-router` selects minimum useful project context and stays read-only.
- `oac-external-docs` checks current official third-party docs before API-sensitive implementation.
- `oac-complex-coder` handles complex multi-file work with planning, incremental execution, optional subagents, and verification.
- `oac-verify-review` validates changes and reports residual risk.

## Operator Rules

- Отвечай на русском, код и коммиты — на английском.
- Не делай коммиты без явного запроса.
- Спрашивай перед крупными рефакторами, destructive actions, remote push, dependency/network operations that require escalation.
- Do not treat prompt text as a security boundary; Codex permissions/sandbox are the real enforcement layer.
- Preserve user changes in the working tree. Do not revert unrelated edits.
