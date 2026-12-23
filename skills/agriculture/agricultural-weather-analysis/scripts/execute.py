"""Executable script for skill: agricultural-weather-analysis."""

import json
import sys

from scientific_tools.skill_kernels import run_kernel


def main() -> None:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    result = run_kernel("agriculture", "agricultural-weather-analysis", payload)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
