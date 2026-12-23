# Developer & Contributor Guide

## Adding a New Skill
1. Create `skills/<category>/<skill-id>/` with:
   - `SKILL.md` (YAML frontmatter `name` and `description` per the Open Agent Skills standard)
   - `README.md`
   - `schemas/input.schema.json` & `schemas/output.schema.json`
   - `scripts/execute.py` & `scripts/validate.py`
   - `references/methodology.md`, `examples/example.json`, `tests/test_skill.py`
2. Register the skill in `skills/registry.json`.
3. Validate with `scientia skills validate` and `pytest`.

## Adding a New Agent
1. Add `<agent-id>.json` under `agents/<discipline>/` and register it in `agents/registry.json`.
2. Ensure all `required_skills` and `optional_skills` exist in `skills/registry.json`.
