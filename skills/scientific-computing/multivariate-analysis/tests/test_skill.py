"""Unit test for skill: multivariate-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_multivariate_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("multivariate-analysis")
    assert res["success"] is True
    assert res["validated"] is True
