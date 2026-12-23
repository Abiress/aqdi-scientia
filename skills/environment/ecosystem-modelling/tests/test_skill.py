"""Unit test for skill: ecosystem-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_ecosystem_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ecosystem-modelling")
    assert res["success"] is True
    assert res["validated"] is True
