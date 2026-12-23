"""Unit test for skill: water-quality-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_water_quality_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("water-quality-analysis")
    assert res["success"] is True
    assert res["validated"] is True
