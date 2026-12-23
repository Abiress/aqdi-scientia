"""Independent validator for skill: experimental-reproducibility-verification."""

import json
import sys

from scientific_tools.skill_kernels import validate_kernel_output


def main() -> None:
    raw = sys.stdin.read().strip()
    data = json.loads(raw) if raw else {}
    output = data.get("output", {})
    print(json.dumps(validate_kernel_output(output)))


if __name__ == "__main__":
    main()
