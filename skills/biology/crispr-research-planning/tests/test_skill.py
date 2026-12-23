"""Unit test for skill: crispr-research-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_crispr_research_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("crispr-research-planning")
    assert res["success"] is True
    assert res["validated"] is True
