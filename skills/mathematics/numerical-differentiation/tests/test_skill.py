"""Unit test for skill: numerical-differentiation."""

from core.skill_runtime.registry import SkillRegistry


def test_numerical_differentiation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("numerical-differentiation")
    assert res["success"] is True
    assert res["validated"] is True
