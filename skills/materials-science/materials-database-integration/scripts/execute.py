"""Executable script for skill: materials-database-integration."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("materials-science", "materials-database-integration", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
