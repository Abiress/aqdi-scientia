"""Unit test for skill: food-processing-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_food_processing_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-processing-optimization")
    assert res["success"] is True
    assert res["validated"] is True
