"""Unit test for skill: economic-impact-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_economic_impact_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("economic-impact-assessment")
    assert res["success"] is True
    assert res["validated"] is True
