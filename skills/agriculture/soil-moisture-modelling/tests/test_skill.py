"""Unit test for skill: soil-moisture-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_soil_moisture_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("soil-moisture-modelling")
    assert res["success"] is True
    assert res["validated"] is True
