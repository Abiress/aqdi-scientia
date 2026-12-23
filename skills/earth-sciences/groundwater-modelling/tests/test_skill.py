"""Unit test for skill: groundwater-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_groundwater_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("groundwater-modelling")
    assert res["success"] is True
    assert res["validated"] is True
