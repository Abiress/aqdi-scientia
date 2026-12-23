"""Unit test for skill: watershed-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_watershed_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("watershed-modelling")
    assert res["success"] is True
    assert res["validated"] is True
