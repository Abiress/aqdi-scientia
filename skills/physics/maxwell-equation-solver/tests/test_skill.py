"""Unit test for skill: maxwell-equation-solver."""

from core.skill_runtime.registry import SkillRegistry


def test_maxwell_equation_solver() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("maxwell-equation-solver")
    assert res["success"] is True
    assert res["validated"] is True
