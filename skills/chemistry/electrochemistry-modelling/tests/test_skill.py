"""Unit test for skill: electrochemistry-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_electrochemistry_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("electrochemistry-modelling")
    assert res["success"] is True
    assert res["validated"] is True
