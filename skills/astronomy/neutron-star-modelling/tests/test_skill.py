"""Unit test for skill: neutron-star-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_neutron_star_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neutron-star-modelling")
    assert res["success"] is True
    assert res["validated"] is True
