"""Unit test for skill: astronomical-catalogue-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_astronomical_catalogue_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("astronomical-catalogue-analysis")
    assert res["success"] is True
    assert res["validated"] is True
