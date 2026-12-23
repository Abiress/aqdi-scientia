"""Unit test for skill: energy-economics-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_energy_economics_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("energy-economics-modelling")
    assert res["success"] is True
    assert res["validated"] is True
