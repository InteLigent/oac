# OpenAgentsControl Porting Context

Owner: local agent workflow
Scope: stable context notes for porting OAC workflow ideas into Codex
Source corpus: `/Users/vaceslav/Projects/opencode/OpenAgentsControl`
Valid until: 2026-09-12

## Stable Claims

- OAC's useful transferable mechanism is minimal context selection before complex work.
- The OpenCode-specific `ContextScout` subagent should not be copied directly into Codex as a mandatory preflight.
- Codex already has AGENTS.md and skill progressive disclosure; the router should select extra project-pattern docs only when those primitives are not enough.
- Context-router output is a ranked list of references. Implementation remains the main agent's work.
- Context files should capture durable conventions and routing hints, not source-code snapshots.
- `.oac/context/navigation.md` is the target-repo root MVI context index. Installed `oac-*` skills still live under `.agents/skills/`.

## OAC Source Anchors

- OpenAgent routing: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/openagent.md`
- OpenCoder complex workflow: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/core/opencoder.md`
- Context map: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/navigation.md`
- ContextScout behavior: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/contextscout.md`
- ExternalScout behavior: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/externalscout.md`
- TestEngineer behavior: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/code/test-engineer.md`
- StageOrchestrator behavior: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/agent/subagents/core/stage-orchestrator.md`
- Multi-stage workflow: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/core/workflows/multi-stage-orchestration.md`
- Project orchestration skill: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/skill/project-orchestration/SKILL.md`
- OAC orientation: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/quick-start.md`
- Agent model: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/agents.md`
- Skill creation: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/guides/adding-skill-basics.md`
- Registry model: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/registry.md`
- Eval model: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/.opencode/context/openagents-repo/core-concepts/evals.md`
- Eval docs: `/Users/vaceslav/Projects/opencode/OpenAgentsControl/evals/README.md`

## Translation Rules

- Prefer Codex skills over OpenCode agents when the behavior is procedural and reusable.
- Prefer `.oac/context/navigation.md` over a large copied `.opencode/context/` tree.
- Keep `oac-openagent-router` as route selection only; implementation belongs in focused helper skills.
- Keep `oac-context-router` read-only; it selects minimum useful project context.
- Keep `oac-external-docs` temporary/cacheable; do not copy external docs into durable project context.
- Keep `oac-complex-coder` as the path for bounded implementation, even when the implementation is multi-file or high-uncertainty; it is not the default for simple edits.
- Keep `oac-multi-stage-coder` as the heavyweight path for delivery-scope feature/epic work that needs Stage 1-5 shaping before implementation. It uses `oac-complex-coder` as its implementation engine for concrete batches.
- Keep `oac-verify-review` responsible for final validation and residual risk reporting.
- Keep heavyweight workflow dependencies under each skill's `references/` tree as optional runtime role templates and schemas, not mandatory public skills or OpenCode registry clones.
- Preserve human approval for large refactors, remote pushes, and architecture binding decisions.
- Use haft for durable reasoning; do not replace DecisionRecords with router notes.
- Treat OAC docs as source references. Check the live OAC path before relying on them.
