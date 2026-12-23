"""Unit test for skill: protein-sequence-alignment."""

from core.skill_runtime.registry import SkillRegistry


def test_protein_sequence_alignment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("protein-sequence-alignment")
    assert res["success"] is True
    assert res["validated"] is True
