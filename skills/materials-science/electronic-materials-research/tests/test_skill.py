"""Unit test for skill: electronic-materials-research."""

from core.skill_runtime.registry import SkillRegistry


def test_electronic_materials_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("electronic-materials-research")
    assert res["success"] is True
    assert res["validated"] is True
