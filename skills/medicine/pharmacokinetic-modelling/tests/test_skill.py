"""Unit test for skill: pharmacokinetic-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_pharmacokinetic_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("pharmacokinetic-modelling")
    assert res["success"] is True
    assert res["validated"] is True
