"""Unit test for skill: reproducible-notebook-generation."""

from core.skill_runtime.registry import SkillRegistry


def test_reproducible_notebook_generation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reproducible-notebook-generation")
    assert res["success"] is True
    assert res["validated"] is True
