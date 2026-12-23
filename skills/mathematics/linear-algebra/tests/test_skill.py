"""Unit test for skill: linear-algebra."""

from core.skill_runtime.registry import SkillRegistry


def test_linear_algebra() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("linear-algebra")
    assert res["success"] is True
    assert res["validated"] is True
