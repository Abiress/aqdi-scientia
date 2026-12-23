"""Unit test for skill: composite-materials-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_composite_materials_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("composite-materials-modelling")
    assert res["success"] is True
    assert res["validated"] is True
