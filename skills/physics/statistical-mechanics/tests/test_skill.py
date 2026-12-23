"""Unit test for skill: statistical-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_statistical_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("statistical-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
