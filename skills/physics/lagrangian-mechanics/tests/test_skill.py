"""Unit test for skill: lagrangian-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_lagrangian_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("lagrangian-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
