"""Unit test for skill: food-composition-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_food_composition_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-composition-analysis")
    assert res["success"] is True
    assert res["validated"] is True
