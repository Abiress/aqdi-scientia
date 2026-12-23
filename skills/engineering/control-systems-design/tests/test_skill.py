"""Unit test for skill: control-systems-design."""

from core.skill_runtime.registry import SkillRegistry


def test_control_systems_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("control-systems-design")
    assert res["success"] is True
    assert res["validated"] is True
