"""Unit test for skill: historical-population-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_historical_population_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("historical-population-modelling")
    assert res["success"] is True
    assert res["validated"] is True
