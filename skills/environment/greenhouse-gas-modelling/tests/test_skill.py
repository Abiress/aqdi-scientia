"""Unit test for skill: greenhouse-gas-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_greenhouse_gas_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("greenhouse-gas-modelling")
    assert res["success"] is True
    assert res["validated"] is True
