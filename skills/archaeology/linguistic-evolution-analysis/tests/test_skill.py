"""Unit test for skill: linguistic-evolution-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_linguistic_evolution_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("linguistic-evolution-analysis")
    assert res["success"] is True
    assert res["validated"] is True
