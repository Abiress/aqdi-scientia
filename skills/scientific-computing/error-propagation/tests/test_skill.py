"""Unit test for skill: error-propagation."""

from core.skill_runtime.registry import SkillRegistry


def test_error_propagation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("error-propagation")
    assert res["success"] is True
    assert res["validated"] is True
