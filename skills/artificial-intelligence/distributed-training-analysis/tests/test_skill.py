"""Unit test for skill: distributed-training-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_distributed_training_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("distributed-training-analysis")
    assert res["success"] is True
    assert res["validated"] is True
