"""Executable script for skill: transformer-architecture-research."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("artificial-intelligence", "transformer-architecture-research", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
