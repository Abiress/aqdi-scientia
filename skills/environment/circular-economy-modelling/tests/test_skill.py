"""Unit test for skill: circular-economy-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_circular_economy_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("circular-economy-modelling")
    assert res["success"] is True
    assert res["validated"] is True
