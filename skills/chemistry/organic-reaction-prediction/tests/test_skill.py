"""Unit test for skill: organic-reaction-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_organic_reaction_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("organic-reaction-prediction")
    assert res["success"] is True
    assert res["validated"] is True
