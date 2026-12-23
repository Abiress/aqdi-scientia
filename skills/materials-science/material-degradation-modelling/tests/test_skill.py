"""Unit test for skill: material-degradation-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_material_degradation_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("material-degradation-modelling")
    assert res["success"] is True
    assert res["validated"] is True
