"""Unit test for skill: microbial-genome-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_microbial_genome_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("microbial-genome-analysis")
    assert res["success"] is True
    assert res["validated"] is True
