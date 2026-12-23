"""Unit test for skill: reaction-pathway-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_reaction_pathway_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reaction-pathway-analysis")
    assert res["success"] is True
    assert res["validated"] is True
