"""Unit test for skill: protein-structure-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_protein_structure_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("protein-structure-analysis")
    assert res["success"] is True
    assert res["validated"] is True
