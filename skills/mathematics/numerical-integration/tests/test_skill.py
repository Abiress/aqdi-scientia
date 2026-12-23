"""Unit test for skill: numerical-integration."""

from core.skill_runtime.registry import SkillRegistry


def test_numerical_integration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("numerical-integration")
    assert res["success"] is True
    assert res["validated"] is True
