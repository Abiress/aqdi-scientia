"""Unit test for skill: econometric-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_econometric_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("econometric-modelling")
    assert res["success"] is True
    assert res["validated"] is True
