"""Executable script for skill: causal-inference."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("economics", "causal-inference", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
