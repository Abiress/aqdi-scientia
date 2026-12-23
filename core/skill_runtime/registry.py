"""Skill Runtime with progressive discovery, installation, validation, and sandboxed execution."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import jsonschema
from pydantic import BaseModel, Field

from core.config.settings import get_settings
from core.database.models import InstalledSkillRecord, get_session
from core.sandbox.runner import run_python_script_sandboxed


class SkillSummary(BaseModel):
    """Lightweight metadata loaded during progressive discovery."""

    number: int
    skill_id: str
    name: str
    category: str
    category_folder: str
    description: str
    version: str = "1.0.0"
    license: str = "Apache-2.0"
    path: str


class SkillDetail(SkillSummary):
    """Full skill details loaded only when a skill is activated."""

    skill_md: str
    input_schema: dict[str, Any] = Field(default_factory=dict)
    output_schema: dict[str, Any] = Field(default_factory=dict)
    example: dict[str, Any] = Field(default_factory=dict)


class SkillRegistry:
    """Manages discovery, installation, validation, and execution of the 500 skills."""

    def __init__(self, skills_dir: Path | None = None, database_url: str | None = None) -> None:
        self.skills_dir = skills_dir or get_settings().skills_dir
        self.database_url = database_url
        self._index: dict[str, SkillSummary] = {}

    def load_index(self) -> dict[str, SkillSummary]:
        """Load only skill names, IDs, categories, and descriptions (progressive discovery)."""
        registry_file = self.skills_dir / "registry.json"
        if not registry_file.exists():
            return {}
        data = json.loads(registry_file.read_text(encoding="utf-8"))
        self._index = {
            item["skill_id"]: SkillSummary.model_validate(item)
            for item in data.get("skills", [])
        }
        return self._index

    def list_skills(self, category: str | None = None) -> list[SkillSummary]:
        if not self._index:
            self.load_index()
        items = list(self._index.values())
        if category:
            items = [
                s for s in items
                if s.category_folder == category or s.category.lower() == category.lower()
            ]
        return sorted(items, key=lambda s: s.number)

    def search_skills(self, query: str) -> list[SkillSummary]:
        if not self._index:
            self.load_index()
        q = query.lower()
        return [
            s for s in self.list_skills()
            if q in s.skill_id or q in s.name.lower() or q in s.description.lower() or q in s.category.lower()
        ]

    def get_skill_summary(self, skill_id: str) -> SkillSummary | None:
        if not self._index:
            self.load_index()
        return self._index.get(skill_id)

    def activate_skill(self, skill_id: str) -> SkillDetail:
        """Load full SKILL.md, schemas, and example for an activated skill."""
        summary = self.get_skill_summary(skill_id)
        if not summary:
            raise KeyError(f"Skill '{skill_id}' not found in registry.")
        base = self.skills_dir / summary.path
        skill_md = (base / "SKILL.md").read_text(encoding="utf-8")
        input_schema = json.loads((base / "schemas" / "input.schema.json").read_text(encoding="utf-8"))
        output_schema = json.loads((base / "schemas" / "output.schema.json").read_text(encoding="utf-8"))
        example = json.loads((base / "examples" / "example.json").read_text(encoding="utf-8"))
        return SkillDetail(
            **summary.model_dump(),
            skill_md=skill_md,
            input_schema=input_schema,
            output_schema=output_schema,
            example=example,
        )

    def install_skill(self, skill_id: str) -> dict[str, Any]:
        """Mark a skill as installed in the local database."""
        summary = self.get_skill_summary(skill_id)
        if not summary:
            raise KeyError(f"Skill '{skill_id}' not found.")
        with get_session(self.database_url) as session:
            existing = session.get(InstalledSkillRecord, skill_id)
            if existing:
                existing.enabled = True
                existing.version = summary.version
            else:
                session.add(
                    InstalledSkillRecord(
                        skill_id=skill_id,
                        category=summary.category_folder,
                        version=summary.version,
                        enabled=True,
                    )
                )
            session.commit()
        return {"skill_id": skill_id, "installed": True, "version": summary.version}

    def remove_skill(self, skill_id: str) -> dict[str, Any]:
        """Uninstall a skill from the local database."""
        with get_session(self.database_url) as session:
            existing = session.get(InstalledSkillRecord, skill_id)
            if existing:
                session.delete(existing)
                session.commit()
                return {"skill_id": skill_id, "removed": True}
        return {"skill_id": skill_id, "removed": False}

    def list_installed_skills(self) -> list[str]:
        """Return IDs of installed skills."""
        with get_session(self.database_url) as session:
            rows = (
                session.query(InstalledSkillRecord)
                .filter(InstalledSkillRecord.enabled.is_(True))
                .all()
            )
            return [r.skill_id for r in rows]

    def validate_skill_directory(self, skill_id: str) -> tuple[bool, list[str]]:
        """Verify a skill directory conforms to the AQDI Scientia Agent Skills standard."""
        summary = self.get_skill_summary(skill_id)
        if not summary:
            return False, [f"Skill '{skill_id}' missing from registry."]
        base = self.skills_dir / summary.path
        required_files = [
            "SKILL.md",
            "README.md",
            "schemas/input.schema.json",
            "schemas/output.schema.json",
            "scripts/execute.py",
            "scripts/validate.py",
            "references/methodology.md",
            "examples/example.json",
            "tests/test_skill.py",
        ]
        errors: list[str] = []
        for rel in required_files:
            if not (base / rel).exists():
                errors.append(f"Missing required file: {rel}")

        skill_md_path = base / "SKILL.md"
        if skill_md_path.exists():
            text = skill_md_path.read_text(encoding="utf-8")
            if not text.startswith("---\n") or f"name: {skill_id}" not in text:
                errors.append("SKILL.md missing valid YAML frontmatter with matching 'name'.")

        return len(errors) == 0, errors

    def execute_skill(self, skill_id: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        """Validate input, run execute.py in sandbox, validate output, and run validate.py."""
        detail = self.activate_skill(skill_id)
        effective_input = payload if payload else detail.example.get("input", {})

        try:
            jsonschema.validate(instance=effective_input, schema=detail.input_schema)
        except jsonschema.ValidationError as exc:
            return {"success": False, "error": f"Input schema validation failed: {exc.message}"}

        base = self.skills_dir / detail.path
        exec_res = run_python_script_sandboxed(base / "scripts" / "execute.py", effective_input)
        if not exec_res.success:
            return {
                "success": False,
                "error": exec_res.stderr or "Execution failed",
                "exit_code": exec_res.exit_code,
            }

        try:
            jsonschema.validate(instance=exec_res.output, schema=detail.output_schema)
        except jsonschema.ValidationError as exc:
            return {
                "success": False,
                "error": f"Output schema validation failed: {exc.message}",
                "output": exec_res.output,
            }

        val_res = run_python_script_sandboxed(
            base / "scripts" / "validate.py",
            {"input": effective_input, "output": exec_res.output},
        )
        return {
            "success": True,
            "skill_id": skill_id,
            "input": effective_input,
            "output": exec_res.output,
            "validated": val_res.success and bool(val_res.output.get("valid", False)),
            "validation_details": val_res.output,
            "duration_seconds": exec_res.duration_seconds,
        }
