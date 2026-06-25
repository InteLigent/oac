# Project Instructions

## Scope

This repository is the Codex-native development, evaluation, and packaging source for porting the useful parts of OpenAgentsControl into portable Codex primitives. Do not copy `.opencode/*` layout or OpenCode-specific permission assumptions 1:1.

Primary source reference for OAC behavior:

`/Users/vaceslav/Projects/opencode/OpenAgentsControl`

## North Star

Follow `.haft/notes/note-20260613-d19744d9.md` and active notes that relate to it, especially `.haft/notes/note-20260623-d89328b2.md`, before expanding the skill set or installer surface. Build practical coding workflow reuse: stable context, controlled planning, explicit approval boundaries, and verification.

## OAC Context Root

Use `.oac/context/navigation.md` as the root MVI context index. It is the target-repo context surface for durable project/workflow context, source anchors, and path verification rules.

`navigation.md` is not the workflow route table. Canonical workflow routing lives in `oac-openagent-router`; the context index tells `oac-context-router` and humans where minimum viable context lives.

In this repository, `oac-*` skills remain under `evals/agent-skill-eval/skills-under-test/` for measured development. In installed target repositories, the installer should place working `oac-*` skills under `.agents/skills/` while keeping context under `.oac/context/`.

## OAC Skills Under Test

OAC-derived workflow skills use the `oac-` prefix, but in this repository they are artifacts under test, not installed day-to-day project skills.

Canonical sources live under:

`evals/agent-skill-eval/skills-under-test/{skill-name}`

Do not add `oac-*` directories under `.agents/skills` unless a new haft decision supersedes `dec-20260623-2bd0143c` (V1: eval-only source tree).

- `oac-openagent-router`
- `oac-context-router`
- `oac-complex-coder`
- `oac-multi-stage-coder`
- `oac-external-docs`
- `oac-verify-review`

## Under-Test Workflow Boundaries

When a measured dry run installs one of these skills into an isolated workspace, these are the expected contracts:

- `oac-openagent-router` classifies and dispatches only.
- `oac-context-router` selects minimum useful project context and stays read-only.
- `oac-external-docs` checks current official third-party docs before API-sensitive implementation.
- `oac-complex-coder` handles complex multi-file work with planning, incremental execution, optional subagents, and verification.
- `oac-multi-stage-coder` handles feature/epic delivery with stage gates and uses `oac-complex-coder` as the implementation engine.
- `oac-verify-review` validates changes and reports residual risk.
- Heavyweight workflow dependencies live under each skill's `references/` tree inside `skills-under-test`, not as installed project skills or OpenCode registry clones.

## Minimum Context Discipline

- Never make blind implementation edits. Read the target file and surrounding code before changing it.
- For simple local edits, also inspect a nearby pattern when style matters and tests/callers when behavior changes.
- For normal repository work, use native Codex behavior plus installed governance/project skills. Do not load or invoke `oac-*` skills from `skills-under-test` except during measured dry runs or explicit artifact-under-test inspection.
- For third-party API/framework/SDK uncertainty, verify current official docs before editing.
- Use focused verification for simple edits and explicit validation/review for behavior/API/test/security changes or skipped/failed checks.
- Treat `skills-under-test/*/references/subagents/*` as runtime role templates for eval targets, not normal project subagents.

## Operator Rules

- Отвечай на русском, код и коммиты — на английском.
- Не делай коммиты без явного запроса.
- Спрашивай перед крупными рефакторами, destructive actions, remote push, dependency/network operations that require escalation.
- Do not treat prompt text as a security boundary; Codex permissions/sandbox are the real enforcement layer.
- Preserve user changes in the working tree. Do not revert unrelated edits.

## Python Tooling

- By default in this repository, use `.venv-agent-skill-eval/bin/python` when instructions or scripts say `python`.
- By default in this repository, use `.venv-agent-skill-eval/bin/pip3.11` when instructions or scripts say `pip`.
- Do not use `python3.8` for measured dry-run tooling unless a specific legacy check explicitly requires it.

## Measured Dry Runs

- Use `agent-skill-eval` as the primary executor for measured dry runs of `oac-*` skills.
- Use the repo-local environment at `.venv-agent-skill-eval/`; it runs Python 3.11 and exposes `.venv-agent-skill-eval/bin/ase`.
- For normal operator-driven runs, prefer `evals/agent-skill-eval/run.sh` and `evals/agent-skill-eval/status.sh` over hand-written `ase run` commands.
- Keep canonical `oac-*` skill sources under `evals/agent-skill-eval/skills-under-test/{skill-name}`.
- Keep eval suites under `evals/agent-skill-eval/{skill-name}/evals/evals.json`.
- Keep eval fixtures under `evals/agent-skill-eval/{skill-name}/evals/fixtures/`.
- Keep reusable post-grade hooks under `evals/agent-skill-eval/scripts/`.
- Keep raw run workspaces under `evals/agent-skill-eval/workspaces/` and summarize durable findings into `.haft/` evidence or notes.
- Keep baseline enabled for measured evidence; use `--no-baseline` only for smoke checks.
- Include negative controls for tasks that should not trigger heavy OAC workflows.
- Prefer deterministic assertions first: quoted `contains` checks, branch/commit/PR negative controls via `should_trigger=false`, and post-grade hooks for file/state contracts.
- Use LLM rubric assertions only for behavior that cannot be checked deterministically; real rubric grading requires `OPENAI_API_KEY` or `OPENROUTER_API_KEY`.
- For the LLM rubric judge, load secrets from local environment or ignored `.env`; never commit API keys. The default OpenAI-compatible judge endpoint is `OPENAI_BASE_URL=https://opencode.ai/zen/v1`.
- Use `--grader-model deepseek-v4-flash-free` as the default LLM rubric judge model unless an eval explicitly documents another judge.
- Use `--agent-model codex=gpt-5.4-mini` as the default tested Codex agent model unless an eval explicitly documents another target model.
- Before running real Codex dry runs, confirm the local `codex` CLI is authenticated and the operator has approved model/tool execution.
- For end-to-end multi-stage evidence, assert stage gates, handoff to `oac-complex-coder`, and `oac-verify-review` closure.
- Use `skill-eval-harness` as a later grading/benchmark-hygiene layer over saved runs when deterministic trace/process checks are needed.
- Use `promptfoo` later only for broader reporting, rubric dashboards, provider matrices, or CI presentation; do not make it the primary executor for real Codex skill trigger validation.
