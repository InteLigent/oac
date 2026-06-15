---
id: note-20260613-acdfff9e
kind: Note
version: 2
status: deprecated
title: Use external-docs clause in Codex context-router
mode: note
valid_until: 2026-09-10T21:48:31Z
created_at: 2026-06-12T21:48:31Z
updated_at: 2026-06-12T22:44:13Z
links:
  - ref: dec-20260612-4eaf4543
    type: relates_to
  - ref: prob-20260613-62b1b9dc
    type: implements
  - ref: sol-20260613-567c6534
    type: implements
---

# Use external-docs clause in Codex context-router

## Observations

- Operator approved rewriting context-router under the new rules after discussing XML-like prompt structure and ExternalScout behavior.
- The implemented rule keeps context-router read-only: it flags External Docs Required when a third-party library/framework/package lacks internal context coverage, but the main Codex agent performs the live docs lookup.
- This intentionally avoids a full OAC ExternalScout port for now because Codex does not provide the same OpenCode subagent permission boundary and Context7 skill contract.

## Rationale

This preserves the useful OAC boundary between internal project context and live external library docs while keeping the current Codex router lightweight and avoiding mandatory network/subagent overhead for small tasks.

## Anchors

- implements `prob-20260613-62b1b9dc`
- implements `sol-20260613-567c6534`
- relates_to `dec-20260612-4eaf4543`

## Affected Files

- `.agents/skills/context-router/SKILL.md`
- `.agents/skills/context-router/agents/openai.yaml`

## Deprecated (2026-06-12)

**Reason:** Superseded by note-20260613-dc89ad70 (Context-router invocation boundary follows universal router decision), which preserves the external-docs clause while correcting the router ownership boundary.
