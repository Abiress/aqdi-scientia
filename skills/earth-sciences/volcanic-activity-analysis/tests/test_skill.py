"""Unit test for skill: volcanic-activity-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_volcanic_activity_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("volcanic-activity-analysis")
    assert res["success"] is True
    assert res["validated"] is True
