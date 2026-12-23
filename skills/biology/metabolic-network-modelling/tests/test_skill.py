"""Unit test for skill: metabolic-network-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_metabolic_network_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("metabolic-network-modelling")
    assert res["success"] is True
    assert res["validated"] is True
