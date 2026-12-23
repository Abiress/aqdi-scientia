"""Unit test for skill: probability-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_probability_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("probability-modelling")
    assert res["success"] is True
    assert res["validated"] is True
