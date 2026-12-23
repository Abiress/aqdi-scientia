"""Unit test for skill: soil-composition-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_soil_composition_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("soil-composition-analysis")
    assert res["success"] is True
    assert res["validated"] is True
