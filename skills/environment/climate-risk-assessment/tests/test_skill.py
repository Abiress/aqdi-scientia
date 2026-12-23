"""Unit test for skill: climate-risk-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_climate_risk_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("climate-risk-assessment")
    assert res["success"] is True
    assert res["validated"] is True
