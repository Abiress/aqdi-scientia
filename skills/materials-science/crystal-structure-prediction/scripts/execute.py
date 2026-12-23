"""Executable script for skill: crystal-structure-prediction."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("materials-science", "crystal-structure-prediction", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
