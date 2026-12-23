"""Unit test for skill: solar-observation-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_solar_observation_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("solar-observation-analysis")
    assert res["success"] is True
    assert res["validated"] is True
