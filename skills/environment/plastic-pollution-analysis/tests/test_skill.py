"""Unit test for skill: plastic-pollution-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_plastic_pollution_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("plastic-pollution-analysis")
    assert res["success"] is True
    assert res["validated"] is True
