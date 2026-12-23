"""Unit test for skill: archaeozoological-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_archaeozoological_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("archaeozoological-analysis")
    assert res["success"] is True
    assert res["validated"] is True
