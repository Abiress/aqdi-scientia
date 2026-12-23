"""Unit test for skill: structural-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_structural_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("structural-analysis")
    assert res["success"] is True
    assert res["validated"] is True
