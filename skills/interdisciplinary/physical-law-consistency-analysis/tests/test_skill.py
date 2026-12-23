"""Unit test for skill: physical-law-consistency-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_physical_law_consistency_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("physical-law-consistency-analysis")
    assert res["success"] is True
    assert res["validated"] is True
