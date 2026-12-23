"""Unit test for skill: aerospace-trajectory-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_aerospace_trajectory_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("aerospace-trajectory-analysis")
    assert res["success"] is True
    assert res["validated"] is True
