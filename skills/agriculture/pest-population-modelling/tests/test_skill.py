"""Unit test for skill: pest-population-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_pest_population_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("pest-population-modelling")
    assert res["success"] is True
    assert res["validated"] is True
