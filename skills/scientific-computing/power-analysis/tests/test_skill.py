"""Unit test for skill: power-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_power_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("power-analysis")
    assert res["success"] is True
    assert res["validated"] is True
