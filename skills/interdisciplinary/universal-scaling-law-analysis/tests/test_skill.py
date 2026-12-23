"""Unit test for skill: universal-scaling-law-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_universal_scaling_law_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("universal-scaling-law-analysis")
    assert res["success"] is True
    assert res["validated"] is True
