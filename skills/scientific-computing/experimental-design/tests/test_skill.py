"""Unit test for skill: experimental-design."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-design")
    assert res["success"] is True
    assert res["validated"] is True
