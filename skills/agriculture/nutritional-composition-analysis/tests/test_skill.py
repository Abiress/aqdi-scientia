"""Unit test for skill: nutritional-composition-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_nutritional_composition_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("nutritional-composition-analysis")
    assert res["success"] is True
    assert res["validated"] is True
