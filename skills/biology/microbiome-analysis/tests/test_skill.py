"""Unit test for skill: microbiome-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_microbiome_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("microbiome-analysis")
    assert res["success"] is True
    assert res["validated"] is True
