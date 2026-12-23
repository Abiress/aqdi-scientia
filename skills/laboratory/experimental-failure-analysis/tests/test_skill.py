"""Unit test for skill: experimental-failure-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_failure_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-failure-analysis")
    assert res["success"] is True
    assert res["validated"] is True
