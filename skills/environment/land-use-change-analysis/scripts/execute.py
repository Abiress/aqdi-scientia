"""Executable script for skill: land-use-change-analysis."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("environment", "land-use-change-analysis", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
