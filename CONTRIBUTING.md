# Contributing to AQDI Scientia

We welcome contributions from scientists, engineers, and open-source developers worldwide.

## Adding a Skill
1. Create a folder under `skills/<category>/<skill-id>/`.
2. Include `SKILL.md`, `README.md`, `schemas/input.schema.json`, `schemas/output.schema.json`, `scripts/execute.py`, `scripts/validate.py`, `references/methodology.md`, `examples/example.json`, and `tests/test_skill.py`.
3. Register the skill in `skills/registry.json`.
4. Run `scientia skills validate` and `pytest`.

## Adding an Agent
1. Add the agent profile JSON under `agents/<discipline>/<agent-id>.json`.
2. Register it in `agents/registry.json`.
3. Ensure its required skills and tools exist and pass validation.

## Pull Request Checklist
- All tests pass (`pytest`)
- Linting passes (`ruff check .`)
- Secret scan passes (`scientia security audit`)
- Third-party licenses are documented and compatible with Apache-2.0
