"""Unit test for skill: health-economics-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_health_economics_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("health-economics-analysis")
    assert res["success"] is True
    assert res["validated"] is True
