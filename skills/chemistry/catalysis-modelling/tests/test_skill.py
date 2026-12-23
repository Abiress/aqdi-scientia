"""Unit test for skill: catalysis-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_catalysis_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("catalysis-modelling")
    assert res["success"] is True
    assert res["validated"] is True
