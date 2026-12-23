"""Unit test for skill: molecular-phylogenetics."""

from core.skill_runtime.registry import SkillRegistry


def test_molecular_phylogenetics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("molecular-phylogenetics")
    assert res["success"] is True
    assert res["validated"] is True
