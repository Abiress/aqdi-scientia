"""Unit test for skill: thermodynamic-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_thermodynamic_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("thermodynamic-modelling")
    assert res["success"] is True
    assert res["validated"] is True
