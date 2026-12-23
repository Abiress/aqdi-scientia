"""Unit test for skill: integer-programming."""

from core.skill_runtime.registry import SkillRegistry


def test_integer_programming() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("integer-programming")
    assert res["success"] is True
    assert res["validated"] is True
