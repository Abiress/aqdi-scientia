"""Unit test for skill: statistical-hypothesis-testing."""

from core.skill_runtime.registry import SkillRegistry


def test_statistical_hypothesis_testing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("statistical-hypothesis-testing")
    assert res["success"] is True
    assert res["validated"] is True
