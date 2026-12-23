"""Unit test for skill: demand-forecasting."""

from core.skill_runtime.registry import SkillRegistry


def test_demand_forecasting() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("demand-forecasting")
    assert res["success"] is True
    assert res["validated"] is True
