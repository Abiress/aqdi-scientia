"""Executable script for skill: causal-mechanism-discovery."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("interdisciplinary", "causal-mechanism-discovery", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
