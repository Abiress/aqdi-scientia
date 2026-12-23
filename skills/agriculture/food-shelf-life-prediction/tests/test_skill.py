"""Unit test for skill: food-shelf-life-prediction."""

from core.skill_runtime.registry import SkillRegistry


def test_food_shelf_life_prediction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-shelf-life-prediction")
    assert res["success"] is True
    assert res["validated"] is True
