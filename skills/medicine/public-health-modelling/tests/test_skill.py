"""Unit test for skill: public-health-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_public_health_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("public-health-modelling")
    assert res["success"] is True
    assert res["validated"] is True
