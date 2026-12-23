"""Executable script for skill: reinforcement-learning-research."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("artificial-intelligence", "reinforcement-learning-research", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
