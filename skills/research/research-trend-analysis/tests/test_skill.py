"""Unit test for skill: research-trend-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_research_trend_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-trend-analysis")
    assert res["success"] is True
    assert res["validated"] is True
