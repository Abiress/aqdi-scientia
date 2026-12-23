"""Unit test for skill: space-weather-forecast-research."""

from core.skill_runtime.registry import SkillRegistry


def test_space_weather_forecast_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("space-weather-forecast-research")
    assert res["success"] is True
    assert res["validated"] is True
