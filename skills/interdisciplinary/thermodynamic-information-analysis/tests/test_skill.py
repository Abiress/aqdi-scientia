"""Unit test for skill: thermodynamic-information-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_thermodynamic_information_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("thermodynamic-information-analysis")
    assert res["success"] is True
    assert res["validated"] is True
