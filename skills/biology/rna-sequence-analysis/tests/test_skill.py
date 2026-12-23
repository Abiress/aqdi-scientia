"""Unit test for skill: rna-sequence-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_rna_sequence_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("rna-sequence-analysis")
    assert res["success"] is True
    assert res["validated"] is True
