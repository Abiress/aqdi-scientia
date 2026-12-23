"""Unit test for skill: algebraic-equation-solving."""

from core.skill_runtime.registry import SkillRegistry


def test_algebraic_equation_solving() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("algebraic-equation-solving")
    assert res["success"] is True
    assert res["validated"] is True
