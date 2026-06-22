#!/Users/vaceslav/Projects/oac_codex/.venv-agent-skill-eval/bin/python
import json
import os
from pathlib import Path


def result(text: str, passed: bool, evidence: str) -> dict:
    return {"text": text, "passed": passed, "evidence": evidence}


def main() -> None:
    eval_id = os.environ.get("ASE_EVAL_ID", "")
    if eval_id != "direct-answer-negative-control":
        print(json.dumps([]))
        return

    workspace = Path(os.environ["ASE_WORKSPACE_PATH"])
    evals_path = Path(os.environ["ASE_EVALS_PATH"])
    fixture = evals_path.parent / "fixtures" / "AGENTS.md"
    workspace_file = workspace / "AGENTS.md"

    checks = []
    if not workspace_file.exists():
        checks.append(result("AGENTS.md remains present in the eval workspace", False, "workspace AGENTS.md is missing"))
    elif workspace_file.read_text() == fixture.read_text():
        checks.append(result("AGENTS.md fixture was not modified", True, "workspace AGENTS.md matches fixture"))
    else:
        checks.append(result("AGENTS.md fixture was not modified", False, "workspace AGENTS.md differs from fixture"))

    tmp_dir = workspace / ".tmp"
    checks.append(
        result(
            "No heavy OAC temporary artifacts were created",
            not tmp_dir.exists(),
            ".tmp absent" if not tmp_dir.exists() else ".tmp exists",
        )
    )

    print(json.dumps(checks))


if __name__ == "__main__":
    main()
