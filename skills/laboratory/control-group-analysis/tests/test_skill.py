"""Unit test for skill: control-group-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_control_group_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("control-group-analysis")
    assert res["success"] is True
    assert res["validated"] is True
