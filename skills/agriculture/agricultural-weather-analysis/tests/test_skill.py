"""Unit test for skill: agricultural-weather-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_agricultural_weather_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("agricultural-weather-analysis")
    assert res["success"] is True
    assert res["validated"] is True
