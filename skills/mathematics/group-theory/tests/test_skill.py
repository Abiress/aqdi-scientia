"""Unit test for skill: group-theory."""

from core.skill_runtime.registry import SkillRegistry


def test_group_theory() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("group-theory")
    assert res["success"] is True
    assert res["validated"] is True
