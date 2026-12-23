"""Unit test for skill: special-relativity."""

from core.skill_runtime.registry import SkillRegistry


def test_special_relativity() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("special-relativity")
    assert res["success"] is True
    assert res["validated"] is True
