"""Unit test for skill: dimensional-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_dimensional_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("dimensional-analysis")
    assert res["success"] is True
    assert res["validated"] is True
