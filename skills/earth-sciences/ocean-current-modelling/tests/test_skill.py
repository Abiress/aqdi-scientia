"""Unit test for skill: ocean-current-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_ocean_current_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ocean-current-modelling")
    assert res["success"] is True
    assert res["validated"] is True
