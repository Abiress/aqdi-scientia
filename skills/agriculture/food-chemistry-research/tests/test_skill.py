"""Unit test for skill: food-chemistry-research."""

from core.skill_runtime.registry import SkillRegistry


def test_food_chemistry_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-chemistry-research")
    assert res["success"] is True
    assert res["validated"] is True
