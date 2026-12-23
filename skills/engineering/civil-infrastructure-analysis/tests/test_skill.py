"""Unit test for skill: civil-infrastructure-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_civil_infrastructure_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("civil-infrastructure-analysis")
    assert res["success"] is True
    assert res["validated"] is True
