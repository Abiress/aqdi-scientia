"""Unit test for skill: number-theory."""

from core.skill_runtime.registry import SkillRegistry


def test_number_theory() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("number-theory")
    assert res["success"] is True
    assert res["validated"] is True
