"""Unit test for skill: time-series-forecasting."""

from core.skill_runtime.registry import SkillRegistry


def test_time_series_forecasting() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("time-series-forecasting")
    assert res["success"] is True
    assert res["validated"] is True
