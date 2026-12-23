"""Executable script for skill: quantum-classical-hybrid-algorithms."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("quantum-computing", "quantum-classical-hybrid-algorithms", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
