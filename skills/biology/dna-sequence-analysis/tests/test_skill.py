"""Unit test for skill: dna-sequence-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_dna_sequence_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("dna-sequence-analysis")
    assert res["success"] is True
    assert res["validated"] is True
