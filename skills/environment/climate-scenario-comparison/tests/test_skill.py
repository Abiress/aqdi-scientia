"""Unit test for skill: climate-scenario-comparison."""

from core.skill_runtime.registry import SkillRegistry


def test_climate_scenario_comparison() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("climate-scenario-comparison")
    assert res["success"] is True
    assert res["validated"] is True
