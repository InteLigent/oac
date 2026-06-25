# OAC Context Navigation

Owner: local agent workflow
Scope: root MVI context index for Codex-native OAC target repositories
Valid until: 2026-09-12

This manifest is the top-level index for durable OAC context. It tells
`oac-context-router` and humans where minimum viable context lives. It is not a
workflow route table; canonical workflow routing lives in `oac-openagent-router`.

## Context Roots

- Local project context: `.oac/context/`
- Shared OAC/Codex core context: not configured
- Development skill source: `evals/agent-skill-eval/skills-under-test/`
- Target-repo installed skill root: `.agents/skills/`
- OAC source reference: `/Users/vaceslav/Projects/opencode/OpenAgentsControl`

Shared core context, when configured later, may fill only generic `core/`
standards and workflow gaps. Never use shared/global context as fallback for
project-specific architecture, domain rules, API routes, schemas, local test
commands, deployment, or feature behavior.

## Structure

```text
.oac/
`-- context/
    |-- navigation.md      # this manifest
    `-- project/README.md  # local OAC porting context and source anchors
```

Planned-but-not-created context categories:

- `core/` - generic coding, testing, review, documentation, and workflow standards
- `project/` - project-specific architecture, workflows, API patterns, and local conventions

Do not assume planned categories exist. Verify paths before recommending them.

## Context Routes

| Task signal | Start here | Then read if needed |
| --- | --- | --- |
| OAC method transfer, context routing, MVI | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/README.md`, `/Users/vaceslav/Projects/opencode/OpenAgentsControl/CONTEXT_SYSTEM_GUIDE.md` |
| Original OAC context map | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/navigation.md` |
| OAC ContextScout behavior | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/contextscout.md` |
| OAC skill migration | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/guides/adding-skill-basics.md` |
| OAC agent/subagent migration | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/agents.md` |
| OAC registry, installer, package layout | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/registry.md` |
| OAC evals or behavior tests | `.oac/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/evals.md` |
| Haft reasoning state | `.haft/notes/note-20260623-ab8728d2.md` | `.haft/notes/note-20260623-d89328b2.md` |

## Workflow Source Anchors

| Workflow concern | Development source | Original OAC reference |
| --- | --- | --- |
| Top-level route selection | `evals/agent-skill-eval/skills-under-test/oac-openagent-router/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/openagent.md` |
| Context selection | `evals/agent-skill-eval/skills-under-test/oac-context-router/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/contextscout.md` |
| Complex implementation | `evals/agent-skill-eval/skills-under-test/oac-complex-coder/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/opencoder.md` |
| Delivery orchestration | `evals/agent-skill-eval/skills-under-test/oac-multi-stage-coder/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/stage-orchestrator.md` |
| External docs preflight | `evals/agent-skill-eval/skills-under-test/oac-external-docs/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/externalscout.md` |
| Verification review | `evals/agent-skill-eval/skills-under-test/oac-verify-review/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/code/test-engineer.md` |

In installed target repositories, the installer should rewrite development skill
source paths to `.agents/skills/oac-*`.

## Categories

**project/** - Local durable context for this starter kit. Start with `.oac/context/project/README.md`.

**core/** - Optional reusable OAC/Codex standards when created. Generic only; never a source of project-specific facts.

**skills/** - Codex-native OAC workflow instructions. Use `oac-openagent-router` as the top-level route selector; use this file only for MVI context lookup.

**skill references/** - Optional schemas, workflow references, and runtime role templates used by heavyweight `oac-*` skills. These are not standalone public skills.

**oac-source/** - Source reference material in `/Users/vaceslav/Projects/opencode/OpenAgentsControl`. Treat it as behavior evidence for porting, not as target filesystem layout.

**haft/** - Decision memory and rationale. Use only when the task asks for decision state, rationale, or governance context.

## Index Rules

- Read this manifest before selecting durable OAC context.
- Do not duplicate `oac-openagent-router` route rules here.
- Search local `.oac/context/project/` before shared core context.
- Use shared core context only for generic standards/workflows.
- Never use shared/global context as fallback for project-specific facts.
- Keep selected context under 5 files unless the operator asks for a full audit.
- Verify paths before recommending them.
- Update this manifest when adding durable context docs; keep it under 120 lines.
