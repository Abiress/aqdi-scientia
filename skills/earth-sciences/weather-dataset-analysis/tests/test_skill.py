"""Unit test for skill: weather-dataset-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_weather_dataset_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("weather-dataset-analysis")
    assert res["success"] is True
    assert res["validated"] is True
