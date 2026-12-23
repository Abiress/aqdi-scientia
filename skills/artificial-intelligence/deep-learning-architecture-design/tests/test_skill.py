"""Unit test for skill: deep-learning-architecture-design."""

from core.skill_runtime.registry import SkillRegistry


def test_deep_learning_architecture_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("deep-learning-architecture-design")
    assert res["success"] is True
    assert res["validated"] is True
