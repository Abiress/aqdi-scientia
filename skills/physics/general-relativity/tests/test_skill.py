"""Unit test for skill: general-relativity."""

from core.skill_runtime.registry import SkillRegistry


def test_general_relativity() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("general-relativity")
    assert res["success"] is True
    assert res["validated"] is True
