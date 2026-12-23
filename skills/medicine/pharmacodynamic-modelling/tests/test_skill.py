"""Unit test for skill: pharmacodynamic-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_pharmacodynamic_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("pharmacodynamic-modelling")
    assert res["success"] is True
    assert res["validated"] is True
