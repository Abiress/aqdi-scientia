"""Unit test for skill: ancient-dna-literature-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_ancient_dna_literature_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ancient-dna-literature-analysis")
    assert res["success"] is True
    assert res["validated"] is True
