#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ASE="$ROOT_DIR/.venv-agent-skill-eval/bin/ase"
PY="$ROOT_DIR/.venv-agent-skill-eval/bin/python"

SKILL_NAME="oac-openagent-router"
AGENT="codex"
AGENT_MODEL="codex=gpt-5.4-mini"
GRADER_MODEL="deepseek-v4-flash-free"
RUNS="1"
TIMEOUT="600"
EVAL_ID=""
BASELINE="--baseline"
ITERATION=""
EXTRA_ARGS=()

usage() {
  cat <<'EOF'
Usage: evals/agent-skill-eval/run.sh [options] [-- extra ase args]

Options:
  --skill NAME          Skill name under evals/agent-skill-eval/skills-under-test (default: oac-openagent-router)
  --eval-id ID          Run one eval case only
  --agent NAME          Agent to run: codex, fake, opencode, claude-code (default: codex)
  --agent-model MODEL   Agent model spec (default: codex=gpt-5.4-mini)
  --grader-model MODEL  LLM rubric judge model (default: deepseek-v4-flash-free)
  --runs N              Runs per case (default: 1)
  --timeout SEC         Per-run timeout (default: 600)
  --iteration N         Explicit iteration number (default: next available)
  --no-baseline         Disable with/without-skill baseline; use only for smoke
  --smoke               Shortcut for --agent fake --no-baseline
  -h, --help            Show this help

Examples:
  evals/agent-skill-eval/run.sh --eval-id direct-answer-negative-control
  evals/agent-skill-eval/run.sh --smoke --eval-id direct-answer-negative-control
  evals/agent-skill-eval/run.sh --skill oac-openagent-router --runs 3
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --skill)
      SKILL_NAME="$2"
      shift 2
      ;;
    --eval-id)
      EVAL_ID="$2"
      shift 2
      ;;
    --agent)
      AGENT="$2"
      shift 2
      ;;
    --agent-model)
      AGENT_MODEL="$2"
      shift 2
      ;;
    --grader-model)
      GRADER_MODEL="$2"
      shift 2
      ;;
    --runs)
      RUNS="$2"
      shift 2
      ;;
    --timeout)
      TIMEOUT="$2"
      shift 2
      ;;
    --iteration)
      ITERATION="$2"
      shift 2
      ;;
    --no-baseline)
      BASELINE="--no-baseline"
      shift
      ;;
    --smoke)
      AGENT="fake"
      BASELINE="--no-baseline"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --)
      shift
      EXTRA_ARGS+=("$@")
      break
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

SKILL_DIR="$ROOT_DIR/evals/agent-skill-eval/skills-under-test/$SKILL_NAME"
EVALS_FILE="$ROOT_DIR/evals/agent-skill-eval/$SKILL_NAME/evals/evals.json"
WORKSPACE_BASE="$ROOT_DIR/evals/agent-skill-eval/workspaces"
WORKSPACE_DIR="$WORKSPACE_BASE/$SKILL_NAME-workspace"
HOOK="ASE_EXPECTED_SKILL_SOURCE=$SKILL_DIR $PY $ROOT_DIR/evals/agent-skill-eval/scripts/check_oac_eval_contracts.py"

if [[ ! -x "$ASE" ]]; then
  echo "agent-skill-eval is not installed at $ASE" >&2
  exit 1
fi

if [[ ! -d "$SKILL_DIR" ]]; then
  echo "Skill directory not found: $SKILL_DIR" >&2
  exit 1
fi

if [[ ! -f "$EVALS_FILE" ]]; then
  echo "Evals file not found: $EVALS_FILE" >&2
  exit 1
fi

if [[ -z "$ITERATION" ]]; then
  ITERATION="$("$PY" "$ROOT_DIR/evals/agent-skill-eval/scripts/next_iteration.py" "$WORKSPACE_DIR")"
elif [[ -d "$WORKSPACE_DIR/iteration-$ITERATION" ]]; then
  echo "Iteration already exists: $WORKSPACE_DIR/iteration-$ITERATION" >&2
  echo "Pick another --iteration or omit it to auto-increment." >&2
  exit 1
fi

echo "Running agent-skill-eval"
echo "  skill:        $SKILL_NAME"
echo "  skill source: $SKILL_DIR"
echo "  evals:        $EVALS_FILE"
echo "  agent:        $AGENT"
echo "  agent model:  $AGENT_MODEL"
echo "  grader model: $GRADER_MODEL"
echo "  baseline:     $BASELINE"
echo "  iteration:    $ITERATION"

ARGS=(
  run
  --agent "$AGENT"
  --agent-model "$AGENT_MODEL"
  --grader-model "$GRADER_MODEL"
  --skill "$SKILL_DIR"
  --evals "$EVALS_FILE"
  --workspace "$WORKSPACE_BASE"
  --iteration "$ITERATION"
  --runs "$RUNS"
  --timeout "$TIMEOUT"
  --budget-action fail
  "$BASELINE"
  --post-grade-command "$HOOK"
)

if [[ -n "$EVAL_ID" ]]; then
  ARGS+=(--eval-id "$EVAL_ID")
fi

if [[ ${#EXTRA_ARGS[@]} -gt 0 ]]; then
  ARGS+=("${EXTRA_ARGS[@]}")
fi

"$ASE" "${ARGS[@]}"

echo
"$ROOT_DIR/evals/agent-skill-eval/status.sh" --skill "$SKILL_NAME" --iteration "$ITERATION"
