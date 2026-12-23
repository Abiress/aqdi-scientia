"""Unit test for skill: federated-learning-research."""

from core.skill_runtime.registry import SkillRegistry


def test_federated_learning_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("federated-learning-research")
    assert res["success"] is True
    assert res["validated"] is True
