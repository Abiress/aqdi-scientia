"""Unit test for skill: molecular-orbital-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_molecular_orbital_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("molecular-orbital-analysis")
    assert res["success"] is True
    assert res["validated"] is True
