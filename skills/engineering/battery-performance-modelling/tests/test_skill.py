"""Unit test for skill: battery-performance-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_battery_performance_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("battery-performance-modelling")
    assert res["success"] is True
    assert res["validated"] is True
