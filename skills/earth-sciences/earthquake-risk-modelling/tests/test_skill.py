"""Unit test for skill: earthquake-risk-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_earthquake_risk_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("earthquake-risk-modelling")
    assert res["success"] is True
    assert res["validated"] is True
