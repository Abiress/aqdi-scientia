"""Unit test for skill: density-functional-theory-workflows."""

from core.skill_runtime.registry import SkillRegistry


def test_density_functional_theory_workflows() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("density-functional-theory-workflows")
    assert res["success"] is True
    assert res["validated"] is True
