"""Unit test for skill: food-microbiology-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_food_microbiology_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-microbiology-analysis")
    assert res["success"] is True
    assert res["validated"] is True
