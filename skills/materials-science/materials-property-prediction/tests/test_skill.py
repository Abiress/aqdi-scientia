"""Unit test for skill: materials-property-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_materials_property_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("materials-property-prediction")
    assert res["success"] is True
    assert res["validated"] is True
