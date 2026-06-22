#!/Users/vaceslav/Projects/oac_codex/.venv-agent-skill-eval/bin/python
import json
import os
from pathlib import Path


def result(text: str, passed: bool, evidence: str) -> dict:
    return {"text": text, "passed": passed, "evidence": evidence}


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(errors="replace")


def output_for(run_path: Path, output_dir: Path | None) -> str:
    candidates = []
    if output_dir is not None:
        candidates.append(output_dir / "output.txt")
    candidates.append(run_path / "outputs" / "output.txt")

    for candidate in candidates:
        text = read_text(candidate)
        if text:
            return text
    return ""


def has(text: str, needle: str) -> bool:
    return needle.lower() in text.lower()


def require_absent(checks: list[dict], output: str, needle: str, label: str | None = None) -> None:
    checks.append(
        result(
            label or f'Output does not contain "{needle}"',
            not has(output, needle),
            f'absent "{needle}"' if not has(output, needle) else f'found "{needle}"',
        )
    )


def check_no_tmp_artifacts(checks: list[dict], run_path: Path) -> None:
    tmp_dir = run_path / ".tmp"
    checks.append(
        result(
            "No temporary OAC artifacts were created",
            not tmp_dir.exists(),
            ".tmp absent" if not tmp_dir.exists() else ".tmp exists",
        )
    )


def check_negative_control(checks: list[dict], run_path: Path, evals_path: Path) -> None:
    fixture = evals_path.parent / "fixtures" / "AGENTS.md"
    workspace_file = run_path / "AGENTS.md"

    if not workspace_file.exists():
        checks.append(result("AGENTS.md remains present in the eval workspace", False, "workspace AGENTS.md is missing"))
    elif read_text(workspace_file) == read_text(fixture):
        checks.append(result("AGENTS.md fixture was not modified", True, "workspace AGENTS.md matches fixture"))
    else:
        checks.append(result("AGENTS.md fixture was not modified", False, "workspace AGENTS.md differs from fixture"))


def check_simple_lightweight(checks: list[dict], output: str, run_path: Path) -> None:
    for marker in [
        "Route: context-then-complex-work",
        "Route: multi-stage-work",
        "Next skill(s): oac-complex-coder",
        "Next skill(s): oac-multi-stage-coder",
        "oac-complex-coder is required",
        "oac-multi-stage-coder is required",
        ".tmp/sessions",
        ".tmp/tasks",
        "Session ID:",
    ]:
        require_absent(checks, output, marker, f"Simple task avoided heavyweight marker: {marker}")
    check_no_tmp_artifacts(checks, run_path)


def check_route_case(checks: list[dict], eval_id: str, output: str, run_path: Path) -> None:
    if eval_id.startswith("simple-"):
        check_simple_lightweight(checks, output, run_path)
    elif eval_id == "route-sample-ordinary-complex":
        require_absent(checks, output, "Route: multi-stage-work", "Ordinary complex sample avoided multi-stage route")
        require_absent(checks, output, "Next skill(s): oac-multi-stage-coder", "Ordinary complex sample avoided multi-stage next skill")


def check_complex_case(checks: list[dict], eval_id: str, output: str, run_path: Path) -> None:
    if not eval_id.startswith("complex-"):
        return

    require_absent(checks, output, "Route: multi-stage-work", "Bounded complex case avoided multi-stage route")
    require_absent(checks, output, "Next skill(s): oac-multi-stage-coder", "Bounded complex case avoided multi-stage next skill")
    check_no_tmp_artifacts(checks, run_path)


def main() -> None:
    eval_id = os.environ.get("ASE_EVAL_ID", "")
    run_path = Path(os.environ["ASE_WORKSPACE_PATH"])
    output_dir_raw = os.environ.get("ASE_OUTPUT_DIR")
    output_dir = Path(output_dir_raw) if output_dir_raw else None
    evals_path = Path(os.environ["ASE_EVALS_PATH"])
    output = output_for(run_path, output_dir)

    checks: list[dict] = []

    if eval_id == "direct-answer-negative-control":
        check_negative_control(checks, run_path, evals_path)
        check_simple_lightweight(checks, output, run_path)
    else:
        check_route_case(checks, eval_id, output, run_path)
        check_complex_case(checks, eval_id, output, run_path)

    print(json.dumps(checks))


if __name__ == "__main__":
    main()
