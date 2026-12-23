"""Unit test for skill: complex-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_complex_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("complex-analysis")
    assert res["success"] is True
    assert res["validated"] is True
