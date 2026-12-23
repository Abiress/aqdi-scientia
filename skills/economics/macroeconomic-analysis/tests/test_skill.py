"""Unit test for skill: macroeconomic-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_macroeconomic_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("macroeconomic-analysis")
    assert res["success"] is True
    assert res["validated"] is True
