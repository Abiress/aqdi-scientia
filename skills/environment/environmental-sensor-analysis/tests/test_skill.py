"""Unit test for skill: environmental-sensor-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_environmental_sensor_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("environmental-sensor-analysis")
    assert res["success"] is True
    assert res["validated"] is True
