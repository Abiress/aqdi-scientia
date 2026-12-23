"""Unit test for skill: phylogenetic-tree-construction."""

from core.skill_runtime.registry import SkillRegistry


def test_phylogenetic_tree_construction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("phylogenetic-tree-construction")
    assert res["success"] is True
    assert res["validated"] is True
