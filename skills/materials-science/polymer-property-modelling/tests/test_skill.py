"""Unit test for skill: polymer-property-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_polymer_property_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("polymer-property-modelling")
    assert res["success"] is True
    assert res["validated"] is True
