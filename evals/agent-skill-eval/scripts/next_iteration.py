#!/Users/vaceslav/Projects/oac_codex/.venv-agent-skill-eval/bin/python
import re
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 2:
        print("usage: next_iteration.py <workspace-dir>", file=sys.stderr)
        raise SystemExit(2)

    workspace = Path(sys.argv[1])
    numbers = []
    if workspace.exists():
        for path in workspace.iterdir():
            match = re.fullmatch(r"iteration-(\d+)", path.name)
            if match and path.is_dir():
                numbers.append(int(match.group(1)))

    print(max(numbers, default=0) + 1)


if __name__ == "__main__":
    main()
