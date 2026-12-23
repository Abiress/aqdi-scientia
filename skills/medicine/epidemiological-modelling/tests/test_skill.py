"""Unit test for skill: epidemiological-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_epidemiological_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("epidemiological-modelling")
    assert res["success"] is True
    assert res["validated"] is True
