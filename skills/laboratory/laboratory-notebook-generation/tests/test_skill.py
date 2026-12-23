"""Unit test for skill: laboratory-notebook-generation."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_notebook_generation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-notebook-generation")
    assert res["success"] is True
    assert res["validated"] is True
