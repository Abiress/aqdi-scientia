"""Unit test for skill: linear-programming."""

from core.skill_runtime.registry import SkillRegistry


def test_linear_programming() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("linear-programming")
    assert res["success"] is True
    assert res["validated"] is True
