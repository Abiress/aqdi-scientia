"""Unit test for skill: real-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_real_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("real-analysis")
    assert res["success"] is True
    assert res["validated"] is True
