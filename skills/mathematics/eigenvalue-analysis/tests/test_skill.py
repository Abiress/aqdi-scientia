"""Unit test for skill: eigenvalue-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_eigenvalue_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("eigenvalue-analysis")
    assert res["success"] is True
    assert res["validated"] is True
