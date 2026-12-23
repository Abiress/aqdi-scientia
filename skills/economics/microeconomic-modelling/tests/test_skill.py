"""Unit test for skill: microeconomic-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_microeconomic_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("microeconomic-modelling")
    assert res["success"] is True
    assert res["validated"] is True
