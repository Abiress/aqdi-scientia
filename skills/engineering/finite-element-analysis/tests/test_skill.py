"""Unit test for skill: finite-element-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_finite_element_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("finite-element-analysis")
    assert res["success"] is True
    assert res["validated"] is True
