# agent-skill-eval setup

This directory contains repo-local setup notes for measured dry runs of the
`oac-*` Codex skills under test.

The canonical skill sources are eval-only artifacts:

```sh
evals/agent-skill-eval/skills-under-test/{skill-name}
```

Do not install `oac-*` skills under `.agents/skills` for normal repository work.
Use `run.sh --skill NAME` to pass one target skill-under-test to an isolated
dry-run workspace.

## Python

The repository default is `python3.11` / `pip3.11` because measured dry-run
tooling requires Python >=3.11. This environment uses a dedicated Python 3.11
virtualenv:

```sh
.venv-agent-skill-eval/bin/python --version
.venv-agent-skill-eval/bin/ase --version
```

## Installed environment

The local virtualenv is:

```sh
.venv-agent-skill-eval/
```

Installed package:

```sh
.venv-agent-skill-eval/bin/python -m pip show agent-skill-eval
```

CLI entrypoints:

```sh
.venv-agent-skill-eval/bin/ase --help
.venv-agent-skill-eval/bin/agent-skill-eval --help
```

## Self-service commands

Run the focused `oac-openagent-router` negative control:

```sh
evals/agent-skill-eval/run.sh --eval-id direct-answer-negative-control
```

Run the full `oac-openagent-router` suite:

```sh
evals/agent-skill-eval/run.sh
```

Run the `dec-20260612-0a9d7366` eval-plan suites:

```sh
evals/agent-skill-eval/run.sh --skill oac-openagent-router
evals/agent-skill-eval/run.sh --skill oac-complex-coder
```

The case inventory and pass thresholds live in
`evals/agent-skill-eval/oac-openagent-router/EVAL_PLAN.md`.

Run another skill suite:

```sh
evals/agent-skill-eval/run.sh --skill oac-openagent-router --eval-id direct-answer-negative-control
```

Show the latest result:

```sh
evals/agent-skill-eval/status.sh
```

Show a specific iteration with evidence:

```sh
evals/agent-skill-eval/status.sh --iteration 2 --evidence
```

The runner auto-increments `--iteration` so previous results are not overwritten.
Use `--iteration N` only when you intentionally want a specific result slot.

## Validate a suite

```sh
.venv-agent-skill-eval/bin/ase validate evals/agent-skill-eval/oac-openagent-router/evals/evals.json
```

## LLM rubric judge

LLM rubric assertions use the OpenAI-compatible client inside
`agent-skill-eval`. Keep credentials in the local environment or ignored
`.env`, not in git.

```sh
cp .env.example .env
```

Set:

```sh
OPENAI_BASE_URL=https://opencode.ai/zen/v1
OPENAI_API_KEY=<local-secret>
```

Do not use a full `/chat/completions` URL as `OPENAI_BASE_URL`; the OpenAI
client appends the chat completions path itself.

Default rubric judge model:

```sh
--grader-model deepseek-v4-flash-free
```

Default tested Codex agent model:

```sh
--agent-model codex=gpt-5.4-mini
```

## Smoke check without Codex

Use this only to verify harness plumbing. It does not measure real Codex skill
behavior.

```sh
.venv-agent-skill-eval/bin/ase run \
  --agent fake \
  --skill evals/agent-skill-eval/skills-under-test/oac-openagent-router \
  --evals evals/agent-skill-eval/oac-openagent-router/evals/evals.json \
  --workspace evals/agent-skill-eval/workspaces \
  --eval-id direct-answer-negative-control \
  --runs 1 \
  --no-baseline \
  --agent-model codex=gpt-5.4-mini \
  --grader-model deepseek-v4-flash-free \
  --post-grade-command ".venv-agent-skill-eval/bin/python evals/agent-skill-eval/scripts/check_oac_eval_contracts.py"
```

## Run a Codex dry run

Use `--workspace` under `evals/agent-skill-eval/workspaces/` so temporary
agent state stays outside durable project context.

Focused negative-control run:

```sh
.venv-agent-skill-eval/bin/ase run \
  --agent codex \
  --skill evals/agent-skill-eval/skills-under-test/oac-openagent-router \
  --evals evals/agent-skill-eval/oac-openagent-router/evals/evals.json \
  --workspace evals/agent-skill-eval/workspaces \
  --eval-id direct-answer-negative-control \
  --runs 1 \
  --timeout 600 \
  --budget-action fail \
  --agent-model codex=gpt-5.4-mini \
  --grader-model deepseek-v4-flash-free \
  --post-grade-command ".venv-agent-skill-eval/bin/python evals/agent-skill-eval/scripts/check_oac_eval_contracts.py"
```

Full suite:

```sh
.venv-agent-skill-eval/bin/ase run \
  --agent codex \
  --skill evals/agent-skill-eval/skills-under-test/oac-openagent-router \
  --evals evals/agent-skill-eval/oac-openagent-router/evals/evals.json \
  --workspace evals/agent-skill-eval/workspaces \
  --runs 1 \
  --timeout 600 \
  --budget-action fail \
  --agent-model codex=gpt-5.4-mini \
  --grader-model deepseek-v4-flash-free \
  --post-grade-command ".venv-agent-skill-eval/bin/python evals/agent-skill-eval/scripts/check_oac_eval_contracts.py"
```

Add `--no-baseline` only for smoke checks. Keep baseline enabled for measured
evidence.

LLM rubric assertions require `OPENAI_API_KEY` or `OPENROUTER_API_KEY`. Without
one, deterministic assertions and post-grade hooks still run, while rubric
assertions are skipped.

## Policy

- Persist only summarized findings into `.haft/`.
- Keep raw dry-run outputs under ignored workspace/result directories.
- Include negative controls for tasks that must not trigger heavy OAC workflows.
- For multi-stage evidence, assert stage gates, handoff to `oac-complex-coder`,
  and verification closure.
