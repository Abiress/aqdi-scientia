"""Unit test for skill: archaeobotanical-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_archaeobotanical_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("archaeobotanical-analysis")
    assert res["success"] is True
    assert res["validated"] is True
