"""Unit test for skill: power-systems-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_power_systems_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("power-systems-analysis")
    assert res["success"] is True
    assert res["validated"] is True
