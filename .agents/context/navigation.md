# Context Navigation

Owner: local agent workflow
Scope: durable context routing for Codex work in `oac_codex`
Valid until: 2026-09-12

This manifest is intentionally compact. It routes to stable project-pattern docs only; use normal code search for volatile implementation details.

## Routes

| Task signal | Start here | Then read if needed |
| --- | --- | --- |
| OAC method transfer, context routing, MVI | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/navigation.md` |
| OAC OpenAgent-style task routing | `.agents/skills/oac-openagent-router/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/openagent.md` |
| OAC OpenCoder-style complex coding | `.agents/skills/oac-complex-coder/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/opencoder.md` |
| OAC ContextScout behavior | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/contextscout.md` |
| OAC ExternalScout behavior | `.agents/skills/oac-external-docs/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/externalscout.md` |
| Codex OAC router skill changes | `.agents/skills/oac-openagent-router/SKILL.md` | `.agents/skills/oac-context-router/SKILL.md` |
| Codex OAC verification workflow | `.agents/skills/oac-verify-review/SKILL.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/code/test-engineer.md` |
| OAC skill migration | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/guides/adding-skill-basics.md` |
| OAC agent/subagent migration | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/agents.md` |
| OAC registry, installer, package layout | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/registry.md` |
| OAC evals or behavior tests | `.agents/context/project/README.md` | `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/evals.md` |
| Haft reasoning state | `.haft/decisions/dec-20260612-4eaf4543.md` | `.haft/solutions/sol-20260612-50497db7.md` |

## Router Rules

- Invoke `oac-context-router` only for complex, cross-file, convention-sensitive, or explicitly routed tasks.
- Invoke `oac-openagent-router` for top-level OAC-style route selection.
- Invoke `oac-complex-coder` for multi-file, dependency-ordered, or high-uncertainty implementation work.
- Invoke `oac-external-docs` before implementation depends on current third-party library/API behavior.
- Invoke `oac-verify-review` before calling complex work complete.
- Keep selected context under 5 files unless the operator asks for a full audit.
- Verify paths before recommending them.
- Update this manifest when adding durable context docs; keep it under 120 lines.
