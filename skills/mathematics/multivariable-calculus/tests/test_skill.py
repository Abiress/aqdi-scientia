"""Unit test for skill: multivariable-calculus."""

from core.skill_runtime.registry import SkillRegistry


def test_multivariable_calculus() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("multivariable-calculus")
    assert res["success"] is True
    assert res["validated"] is True
