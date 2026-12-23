"""Unit test for skill: calculus-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_calculus_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("calculus-analysis")
    assert res["success"] is True
    assert res["validated"] is True
