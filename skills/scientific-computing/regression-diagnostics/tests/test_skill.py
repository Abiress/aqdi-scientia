"""Unit test for skill: regression-diagnostics."""

from core.skill_runtime.registry import SkillRegistry


def test_regression_diagnostics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("regression-diagnostics")
    assert res["success"] is True
    assert res["validated"] is True
