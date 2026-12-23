"""Unit test for skill: protein-folding-research."""

from core.skill_runtime.registry import SkillRegistry


def test_protein_folding_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("protein-folding-research")
    assert res["success"] is True
    assert res["validated"] is True
