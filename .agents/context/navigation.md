# Context Navigation

Owner: local agent workflow
Scope: durable context routing for Codex work in `oac_codex`
Valid until: 2026-09-12

This manifest is the top-level context index for the OAC-to-Codex starter kit. It routes to stable project-pattern docs and source anchors only; use normal code search for volatile implementation details.

## Context Roots

- Local project context: `.agents/context/`
- Shared OAC/Codex core context: not configured
- OAC source reference: `/Users/vaceslav/Projects/opencode/OpenAgentsControl`

Shared core context, when configured later, may fill only generic `core/` standards and workflow gaps. Never use shared/global context as fallback for project-specific architecture, domain rules, API routes, schemas, local test commands, deployment, or feature behavior.

## Structure

```text
.agents/
|-- context/
|   |-- navigation.md      # this manifest
|   `-- project/README.md  # local OAC porting context and source anchors
`-- skills/
    |-- oac-complex-coder/references/      # complex implementation schemas/templates
    `-- oac-multi-stage-coder/references/  # stage delivery schemas/templates
```

Planned-but-not-created context categories:

- `core/` - generic coding, testing, review, documentation, and workflow standards
- `project/` - project-specific architecture, workflows, API patterns, and local conventions

Do not assume planned categories exist. Verify paths before recommending them.

## Quick Routes

| Task signal | Start here | Then read if needed |
| --- | --- | --- |
| OAC method transfer, context routing, MVI | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/navigation.md` |
| OAC OpenAgent-style task routing | `.agents/skills/oac-openagent-router/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/openagent.md` |
| OAC OpenCoder-style complex coding | `.agents/skills/oac-complex-coder/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/opencoder.md` |
| OAC StageOrchestrator-style delivery for delivery-scope complexity | `.agents/skills/oac-multi-stage-coder/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/stage-orchestrator.md` |
| OAC project orchestration workflow | `.agents/skills/oac-multi-stage-coder/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/skill/project-orchestration/SKILL.md` |
| OpenCoder runtime role templates | `.agents/skills/oac-complex-coder/references/delegation-policy.md` | `.agents/skills/oac-complex-coder/references/task-schema.md`, `.agents/skills/oac-complex-coder/references/batch-execution.md`, `.agents/skills/oac-complex-coder/references/role-output-contracts.md` |
| Multi-stage planning templates | `.agents/skills/oac-multi-stage-coder/references/planning-agents.md` | `.agents/skills/oac-multi-stage-coder/references/subagents/architecture-analyzer.md` |
| OAC ContextScout behavior | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/contextscout.md` |
| OAC ExternalScout behavior | `.agents/skills/oac-external-docs/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/externalscout.md` |
| Codex OAC router skill changes | `.agents/skills/oac-openagent-router/SKILL.md` | `.agents/skills/oac-context-router/SKILL.md` |
| Codex OAC verification workflow | `.agents/skills/oac-verify-review/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/code/test-engineer.md` |
| OAC skill migration | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/guides/adding-skill-basics.md` |
| OAC agent/subagent migration | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/agents.md` |
| OAC registry, installer, package layout | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/registry.md` |
| OAC evals or behavior tests | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/evals.md` |
| Haft reasoning state | `.haft/decisions/dec-20260612-4eaf4543.md` | `.haft/solutions/sol-20260612-50497db7.md` |

## Categories

**project/** - Local durable context for this starter kit. Start with `.agents/context/project/README.md`.

**skills/** - Codex-native OAC workflow instructions. Use `.agents/skills/oac-openagent-router/SKILL.md` as the top-level route selector, then inspect focused `oac-*` skills only when that route applies.

**skill references/** - Optional schemas, workflow references, and runtime role templates used by heavyweight `oac-*` skills. These are not standalone public skills.

**oac-source/** - Source reference material in `/Users/vaceslav/Projects/opencode/OpenAgentsControl`. Treat it as behavior evidence for porting, not as target filesystem layout.

**haft/** - Decision memory and rationale. Use only when the task asks for decision state, rationale, or governance context.

## Router Rules

- Invoke `oac-context-router` only for complex, cross-file, convention-sensitive, or explicitly routed tasks.
- Treat `oac-context-router` as a downstream skill; `oac-openagent-router` is the top-level route selector.
- Route by context risk, not only by file count; one-file changes may still need MVI context.
- Use `simple-local-edit` only when minimum local context is enough: target file, surrounding code, nearby pattern if style matters, tests/callers if behavior changes.
- Use `context-then-simple-edit` when implementation is small but project conventions, standards, or domain rules matter.
- Use `context-then-complex-work` when context risk combines with multi-file, architectural, dependency-ordered, or high-uncertainty work.
- Invoke `oac-openagent-router` for top-level OAC-style route selection.
- Invoke `oac-complex-coder` for bounded multi-file, dependency-ordered, or high-uncertainty implementation work.
- Invoke `oac-multi-stage-coder` only for delivery-scope complexity: feature/epic delivery that needs stage gates, planning-agent style decomposition, contracts-before-implementation, parallel batches, integration validation, rollback, or learning capture before implementation.
- `oac-multi-stage-coder` uses `oac-complex-coder` as its implementation engine for concrete batches; it does not replace the complex implementation workflow.
- Use heavyweight skill `references/` files progressively only when the selected route needs them.
- Invoke `oac-external-docs` directly when current external API behavior is the primary risk.
- Invoke `oac-context-router` before `oac-external-docs` when project conventions, internal coverage, or MVI context may affect how the external API should be used.
- Invoke `oac-verify-review` before calling complex work complete.
- Search internal context coverage before requiring external docs.
- Use shared core context only if configured and only for generic standards/workflows.
- Never use shared/global context as fallback for project-specific facts.
- Keep selected context under 5 files unless the operator asks for a full audit.
- Verify paths before recommending them.
- Update this manifest when adding durable context docs; keep it under 120 lines.
