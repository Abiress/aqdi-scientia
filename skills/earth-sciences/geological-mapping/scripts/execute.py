"""Executable script for skill: geological-mapping."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("earth-sciences", "geological-mapping", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
