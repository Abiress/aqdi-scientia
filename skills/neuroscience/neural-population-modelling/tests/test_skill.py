"""Unit test for skill: neural-population-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_neural_population_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neural-population-modelling")
    assert res["success"] is True
    assert res["validated"] is True
