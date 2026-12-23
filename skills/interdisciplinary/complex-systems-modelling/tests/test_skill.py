"""Unit test for skill: complex-systems-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_complex_systems_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("complex-systems-modelling")
    assert res["success"] is True
    assert res["validated"] is True
