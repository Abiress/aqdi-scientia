"""Unit test for skill: nonlinear-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_nonlinear_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("nonlinear-optimization")
    assert res["success"] is True
    assert res["validated"] is True
