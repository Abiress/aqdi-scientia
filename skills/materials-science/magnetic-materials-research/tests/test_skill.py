"""Unit test for skill: magnetic-materials-research."""

from core.skill_runtime.registry import SkillRegistry


def test_magnetic_materials_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("magnetic-materials-research")
    assert res["success"] is True
    assert res["validated"] is True
