"""Unit test for skill: food-safety-risk-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_food_safety_risk_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("food-safety-risk-assessment")
    assert res["success"] is True
    assert res["validated"] is True
