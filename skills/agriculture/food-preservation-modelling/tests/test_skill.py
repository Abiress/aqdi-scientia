"""Unit test for skill: food-preservation-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_food_preservation_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-preservation-modelling")
    assert res["success"] is True
    assert res["validated"] is True
