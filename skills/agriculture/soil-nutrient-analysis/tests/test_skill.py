"""Unit test for skill: soil-nutrient-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_soil_nutrient_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("soil-nutrient-analysis")
    assert res["success"] is True
    assert res["validated"] is True
