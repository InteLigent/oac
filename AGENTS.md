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
- `oac-multi-stage-coder`
- `oac-external-docs`
- `oac-verify-review`

## Workflow Boundaries

- `oac-openagent-router` classifies and dispatches only.
- `oac-context-router` selects minimum useful project context and stays read-only.
- `oac-external-docs` checks current official third-party docs before API-sensitive implementation.
- `oac-complex-coder` handles complex multi-file work with planning, incremental execution, optional subagents, and verification.
- `oac-multi-stage-coder` handles feature/epic delivery with stage gates and uses `oac-complex-coder` as the implementation engine.
- `oac-verify-review` validates changes and reports residual risk.
- Heavyweight workflow dependencies live under each skill's `references/` tree, not as public skills or OpenCode registry clones.

## Minimum Context Discipline

- Never make blind implementation edits. Read the target file and surrounding code before changing it.
- For simple local edits, also inspect a nearby pattern when style matters and tests/callers when behavior changes.
- Use `oac-context-router` by context risk, not file count. One-file changes still need MVI context when project conventions, architecture, domain rules, API contracts, tests, build, release, docs, auth, security, database, migrations, or unfamiliar modules are involved.
- Use `oac-external-docs` directly when current third-party API/framework/SDK behavior is the primary risk. Use `oac-context-router` first when project conventions, internal coverage, or MVI context may affect how that external API should be used.
- Use `oac-complex-coder` for multi-file, dependency-ordered, architectural, high-uncertainty, or planned-verification work.
- Use `oac-multi-stage-coder` for feature/epic delivery that needs architecture decomposition, story mapping, prioritization, contracts-before-implementation, stage gates, parallel batches, integration validation, rollback, or learning capture.
- Use focused verification for simple edits and `oac-verify-review` for complex work, behavior/API/test/security changes, or skipped/failed verification.
- Use `oac-complex-coder/references/subagents/*` and `oac-multi-stage-coder/references/subagents/*` as internal runtime role templates only when delegation is justified.

## Operator Rules

- Отвечай на русском, код и коммиты — на английском.
- Не делай коммиты без явного запроса.
- Спрашивай перед крупными рефакторами, destructive actions, remote push, dependency/network operations that require escalation.
- Do not treat prompt text as a security boundary; Codex permissions/sandbox are the real enforcement layer.
- Preserve user changes in the working tree. Do not revert unrelated edits.

## Python Tooling

- By default in this repository, use `python3.11` when instructions or scripts say `python`.
- By default in this repository, use `pip3.11` when instructions or scripts say `pip`.
- Do not use `python3.8` for measured dry-run tooling unless a specific legacy check explicitly requires it.

## Measured Dry Runs

- Use `agent-skill-eval` as the primary executor for measured dry runs of `oac-*` skills.
- Use the repo-local environment at `.venv-agent-skill-eval/`; it runs Python 3.11 and exposes `.venv-agent-skill-eval/bin/ase`.
- For normal operator-driven runs, prefer `evals/agent-skill-eval/run.sh` and `evals/agent-skill-eval/status.sh` over hand-written `ase run` commands.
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
