"""Unit test for skill: heat-transfer-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_heat_transfer_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("heat-transfer-modelling")
    assert res["success"] is True
    assert res["validated"] is True
