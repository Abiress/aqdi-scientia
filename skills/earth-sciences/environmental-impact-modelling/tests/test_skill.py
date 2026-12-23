"""Unit test for skill: environmental-impact-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_environmental_impact_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("environmental-impact-modelling")
    assert res["success"] is True
    assert res["validated"] is True
