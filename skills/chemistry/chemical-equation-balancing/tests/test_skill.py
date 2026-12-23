"""Unit test for skill: chemical-equation-balancing."""

from core.skill_runtime.registry import SkillRegistry


def test_chemical_equation_balancing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chemical-equation-balancing")
    assert res["success"] is True
    assert res["validated"] is True
