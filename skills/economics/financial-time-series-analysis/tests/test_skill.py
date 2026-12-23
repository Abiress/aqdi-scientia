"""Unit test for skill: financial-time-series-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_financial_time_series_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("financial-time-series-analysis")
    assert res["success"] is True
    assert res["validated"] is True
