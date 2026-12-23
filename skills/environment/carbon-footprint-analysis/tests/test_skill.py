"""Unit test for skill: carbon-footprint-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_carbon_footprint_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("carbon-footprint-analysis")
    assert res["success"] is True
    assert res["validated"] is True
