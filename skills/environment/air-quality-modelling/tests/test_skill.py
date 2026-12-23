"""Unit test for skill: air-quality-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_air_quality_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("air-quality-modelling")
    assert res["success"] is True
    assert res["validated"] is True
