"""Unit test for skill: species-distribution-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_species_distribution_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("species-distribution-modelling")
    assert res["success"] is True
    assert res["validated"] is True
