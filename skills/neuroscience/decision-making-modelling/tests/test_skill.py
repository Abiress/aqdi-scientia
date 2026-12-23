"""Unit test for skill: decision-making-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_decision_making_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("decision-making-modelling")
    assert res["success"] is True
    assert res["validated"] is True
