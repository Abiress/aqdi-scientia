"""Unit test for skill: experimental-control-design."""

from core.skill_runtime.registry import SkillRegistry


def test_experimental_control_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experimental-control-design")
    assert res["success"] is True
    assert res["validated"] is True
