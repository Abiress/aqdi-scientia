"""Unit test for skill: rock-classification."""

from core.skill_runtime.registry import SkillRegistry


def test_rock_classification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("rock-classification")
    assert res["success"] is True
    assert res["validated"] is True
