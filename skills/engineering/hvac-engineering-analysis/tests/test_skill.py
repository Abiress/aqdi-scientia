"""Unit test for skill: hvac-engineering-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_hvac_engineering_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("hvac-engineering-analysis")
    assert res["success"] is True
    assert res["validated"] is True
