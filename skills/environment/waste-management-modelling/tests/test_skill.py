"""Unit test for skill: waste-management-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_waste_management_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("waste-management-modelling")
    assert res["success"] is True
    assert res["validated"] is True
