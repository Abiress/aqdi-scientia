"""Unit test for skill: memory-research-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_memory_research_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("memory-research-analysis")
    assert res["success"] is True
    assert res["validated"] is True
