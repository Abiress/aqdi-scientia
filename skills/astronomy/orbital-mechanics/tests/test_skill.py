"""Unit test for skill: orbital-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_orbital_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("orbital-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
