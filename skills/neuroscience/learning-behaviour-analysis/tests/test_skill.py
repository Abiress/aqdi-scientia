"""Unit test for skill: learning-behaviour-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_learning_behaviour_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("learning-behaviour-analysis")
    assert res["success"] is True
    assert res["validated"] is True
