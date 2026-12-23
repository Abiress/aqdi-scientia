"""Unit test for skill: celestial-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_celestial_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("celestial-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
