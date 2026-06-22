#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ASE="$ROOT_DIR/.venv-agent-skill-eval/bin/ase"

SKILL_NAME="oac-openagent-router"
ITERATION=""
FORMAT="table"
SHOW_EVIDENCE="false"
FAILURES_ONLY="false"

usage() {
  cat <<'EOF'
Usage: evals/agent-skill-eval/status.sh [options]

Options:
  --skill NAME       Skill name (default: oac-openagent-router)
  --iteration N      Specific iteration (default: latest)
  --markdown         Print report as markdown
  --evidence         Include failed/skipped assertion evidence
  --failures-only    Show only failed runs in report section
  -h, --help         Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --skill)
      SKILL_NAME="$2"
      shift 2
      ;;
    --iteration)
      ITERATION="$2"
      shift 2
      ;;
    --markdown)
      FORMAT="markdown"
      shift
      ;;
    --evidence)
      SHOW_EVIDENCE="true"
      shift
      ;;
    --failures-only)
      FAILURES_ONLY="true"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

WORKSPACE="$ROOT_DIR/evals/agent-skill-eval/workspaces/$SKILL_NAME-workspace"

if [[ ! -d "$WORKSPACE" ]]; then
  echo "No workspace found: $WORKSPACE" >&2
  exit 1
fi

STATUS_ARGS=(--workspace "$WORKSPACE")
REPORT_ARGS=(--workspace "$WORKSPACE" --format "$FORMAT")

if [[ -n "$ITERATION" ]]; then
  STATUS_ARGS+=(--iteration "$ITERATION")
  REPORT_ARGS+=(--iteration "$ITERATION")
fi

if [[ "$SHOW_EVIDENCE" == "true" ]]; then
  REPORT_ARGS+=(--show-evidence)
fi

if [[ "$FAILURES_ONLY" == "true" ]]; then
  REPORT_ARGS+=(--failures-only)
fi

"$ASE" status "${STATUS_ARGS[@]}"
echo
"$ASE" report "${REPORT_ARGS[@]}"
