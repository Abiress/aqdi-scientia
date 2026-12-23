"""Unit test for skill: reinforcement-learning-research."""

from core.skill_runtime.registry import SkillRegistry


def test_reinforcement_learning_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reinforcement-learning-research")
    assert res["success"] is True
    assert res["validated"] is True
