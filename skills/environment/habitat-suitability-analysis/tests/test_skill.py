"""Unit test for skill: habitat-suitability-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_habitat_suitability_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("habitat-suitability-analysis")
    assert res["success"] is True
    assert res["validated"] is True
