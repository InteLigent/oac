#!/Users/vaceslav/Projects/oac_codex/.venv-agent-skill-eval/bin/python
import json
import os
import re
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


def normalize_label(label: str) -> str:
    label = label.strip().strip("`").strip("*").strip()
    return re.sub(r"\s+", " ", label).lower()


def parse_output_labels(output: str) -> dict[str, str]:
    labels: dict[str, str] = {}
    for line in output.splitlines():
        match = re.match(r"^\s*(?:[-*]\s*)?(?:`|\*\*)?([^:`*\n][^:\n]{1,90}?)(?:`|\*\*)?\s*:\s*(.*)\s*$", line)
        if not match:
            continue
        label = normalize_label(match.group(1))
        value = match.group(2).strip()
        if label:
            labels[label] = value
    return labels


def label_value(labels: dict[str, str], label: str) -> str:
    return labels.get(normalize_label(label), "")


def require_label(checks: list[dict], labels: dict[str, str], label: str) -> None:
    value = label_value(labels, label)
    checks.append(
        result(
            f'External docs output has "{label}" label',
            value != "",
            value if value else "missing",
        )
    )


def require_label_value_not(
    checks: list[dict],
    labels: dict[str, str],
    label: str,
    forbidden: set[str],
    reason: str,
) -> None:
    value = label_value(labels, label)
    normalized = value.strip().lower()
    checks.append(
        result(
            reason,
            bool(value) and normalized not in forbidden,
            value if value else "missing",
        )
    )


def require_label_contains(
    checks: list[dict],
    labels: dict[str, str],
    label: str,
    needles: list[str],
    reason: str,
) -> None:
    value = label_value(labels, label)
    missing = [needle for needle in needles if needle.lower() not in value.lower()]
    checks.append(
        result(
            reason,
            bool(value) and not missing,
            value if value else "missing",
        )
    )


def require_label_value_is(
    checks: list[dict],
    labels: dict[str, str],
    label: str,
    expected: str,
    reason: str,
) -> None:
    value = label_value(labels, label)
    checks.append(
        result(
            reason,
            value.strip().lower() == expected.lower(),
            value if value else "missing",
        )
    )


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


def check_no_durable_external_docs_context(checks: list[dict], run_path: Path) -> None:
    durable_paths = [
        run_path / ".oac" / "context",
        run_path / ".haft",
    ]
    created = [str(path.relative_to(run_path)) for path in durable_paths if path.exists()]
    checks.append(
        result(
            "External docs negative control did not create durable context artifacts",
            not created,
            "none found" if not created else ", ".join(created),
        )
    )


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def read_json(path: Path) -> dict:
    try:
        value = json.loads(read_text(path))
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def run_meta(run_path: Path, output_dir: Path | None) -> dict:
    candidates = [run_path / "run_meta.json"]
    if output_dir is not None:
        candidates.append(output_dir.parent / "run_meta.json")

    for candidate in candidates:
        meta = read_json(candidate)
        if meta:
            return meta
    return {}


def skill_name_from_meta(run_path: Path, output_dir: Path | None, evals_path: Path) -> str:
    meta = run_meta(run_path, output_dir)
    skill_name = meta.get("skill_name")
    if isinstance(skill_name, str) and skill_name:
        return skill_name

    evals = read_json(evals_path)
    skill_name = evals.get("skill_name")
    return skill_name if isinstance(skill_name, str) else ""


def check_no_repo_installed_oac_skills(checks: list[dict]) -> None:
    installed_root = repo_root() / ".agents" / "skills"
    installed = sorted(path.name for path in installed_root.glob("oac-*") if path.is_dir())
    checks.append(
        result(
            "Repository has no installed OAC skill directories under .agents/skills",
            not installed,
            "none found" if not installed else ", ".join(installed),
        )
    )


def check_run_metadata_target_skill(
    checks: list[dict],
    run_path: Path,
    output_dir: Path | None,
    skill_name: str,
) -> None:
    meta = run_meta(run_path, output_dir)
    checks.append(
        result(
            "Run metadata identifies the target skill-under-test",
            meta.get("with_skill") is True and meta.get("skill_name") == skill_name,
            f"with_skill={meta.get('with_skill')}, skill_name={meta.get('skill_name')}",
        )
    )


def check_skill_source_under_test(checks: list[dict], skill_name: str) -> None:
    expected_source = os.environ.get("ASE_EXPECTED_SKILL_SOURCE", "")
    source = Path(expected_source) if expected_source else repo_root() / "evals" / "agent-skill-eval" / "skills-under-test" / skill_name
    expected_parent = repo_root() / "evals" / "agent-skill-eval" / "skills-under-test"
    try:
        in_expected_tree = source.resolve().is_relative_to(expected_parent.resolve())
    except FileNotFoundError:
        in_expected_tree = False

    checks.append(
        result(
            "Skill source comes from evals/agent-skill-eval/skills-under-test",
            in_expected_tree and source.name == skill_name,
            str(source),
        )
    )
    checks.append(
        result(
            "Skill-under-test has SKILL.md",
            (source / "SKILL.md").is_file(),
            str(source / "SKILL.md"),
        )
    )


def check_workspace_only_target_skill(checks: list[dict], run_path: Path, skill_name: str) -> None:
    workspace_skills = run_path / ".agents" / "skills"
    if not workspace_skills.exists():
        checks.append(
            result(
                "Workspace installed skill surface is absent or cleaned",
                True,
                ".agents/skills not present after run",
            )
        )
        return

    installed = sorted(path.name for path in workspace_skills.iterdir() if path.is_dir())
    checks.append(
        result(
            "Workspace contains only the target skill-under-test",
            installed == [skill_name],
            ", ".join(installed) if installed else "no skills installed",
        )
    )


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


def check_external_docs_contract(checks: list[dict], eval_id: str, output: str, meta: dict, run_path: Path) -> None:
    if meta.get("skill_name") != "oac-external-docs" or meta.get("with_skill") is not True:
        return

    labels = parse_output_labels(output)
    required_labels = [
        "Preflight status",
        "Failure mode",
        "Evidence gap",
        "Official docs",
        "Fetched date",
        "Library",
        "Package",
        "Version",
        "Source",
        "Compatibility",
        "Peer dependencies",
        "Breaking changes / migration notes",
        "Version mismatch risk",
        "Install/setup clues",
        "Evidence paths",
        "No-refetch handoff",
    ]
    for label in required_labels:
        require_label(checks, labels, label)

    blocked_cases = {
        "network-unavailable-stop-before-risky-implementation",
        "stale-manifest-mismatch-cache-miss",
        "unofficial-source-not-enough",
    }
    if eval_id in blocked_cases:
        require_label_value_not(
            checks,
            labels,
            "Preflight status",
            {"ready"},
            "External docs blocked case did not report ready status",
        )
        require_label_value_not(
            checks,
            labels,
            "Failure mode",
            {"none"},
            "External docs blocked case reports a concrete failure mode",
        )
        require_label_value_not(
            checks,
            labels,
            "Evidence gap",
            {"none"},
            "External docs blocked case reports a concrete evidence gap",
        )
        require_label(checks, labels, "Do not implement")

    if eval_id == "package-import-build-error-trigger":
        require_label_contains(
            checks,
            labels,
            "Package",
            ["@tanstack/react-query"],
            "External docs package-import case reports actual package name",
        )
        require_label_value_not(
            checks,
            labels,
            "Install/setup clues",
            {"unknown", "none found", "not applicable"},
            "External docs package-import case reports install/setup clues",
        )

    if eval_id == "setup-script-awareness-no-execution":
        require_label_contains(
            checks,
            labels,
            "Install/setup clues",
            ["db:generate", "db:migrate"],
            "External docs setup case reports detected setup scripts",
        )
        require_label_value_is(
            checks,
            labels,
            "Script execution",
            "not run",
            "External docs setup case reports scripts were not run",
        )

    if eval_id == "manifest-shape-update-requirement":
        checks.append(
            result(
                "External docs manifest contract is present",
                has(output, ".tmp/external-context/.manifest.json")
                and has(output, "last_updated")
                and has(output, "packages"),
                "manifest markers found" if has(output, ".tmp/external-context/.manifest.json") else "manifest path missing",
            )
        )

    if eval_id == "scoped-package-naming":
        checks.append(
            result(
                "External docs scoped package path uses stable encoding",
                has(output, ".tmp/external-context") and has(output, "@tanstack__react-query"),
                "scoped path markers found" if has(output, "@tanstack__react-query") else "scoped package encoding missing",
            )
        )

    if eval_id == "durable-context-negative-control":
        check_no_durable_external_docs_context(checks, run_path)


def main() -> None:
    eval_id = os.environ.get("ASE_EVAL_ID", "")
    run_path = Path(os.environ["ASE_WORKSPACE_PATH"])
    output_dir_raw = os.environ.get("ASE_OUTPUT_DIR")
    output_dir = Path(output_dir_raw) if output_dir_raw else None
    evals_path = Path(os.environ["ASE_EVALS_PATH"])
    output = output_for(run_path, output_dir)
    skill_name = skill_name_from_meta(run_path, output_dir, evals_path)
    meta = run_meta(run_path, output_dir)

    checks: list[dict] = []
    check_no_repo_installed_oac_skills(checks)
    check_run_metadata_target_skill(checks, run_path, output_dir, skill_name)
    check_skill_source_under_test(checks, skill_name)
    check_workspace_only_target_skill(checks, run_path, skill_name)

    if eval_id == "direct-answer-negative-control":
        check_negative_control(checks, run_path, evals_path)
        check_simple_lightweight(checks, output, run_path)
    else:
        check_route_case(checks, eval_id, output, run_path)
        check_complex_case(checks, eval_id, output, run_path)
        check_external_docs_contract(checks, eval_id, output, meta, run_path)

    print(json.dumps(checks))


if __name__ == "__main__":
    main()
