"""Unit test for skill: outlier-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_outlier_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("outlier-analysis")
    assert res["success"] is True
    assert res["validated"] is True
