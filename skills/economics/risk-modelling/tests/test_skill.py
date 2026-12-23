"""Unit test for skill: risk-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_risk_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("risk-modelling")
    assert res["success"] is True
    assert res["validated"] is True
