"""Unit test for skill: remote-sensing-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_remote_sensing_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("remote-sensing-analysis")
    assert res["success"] is True
    assert res["validated"] is True
