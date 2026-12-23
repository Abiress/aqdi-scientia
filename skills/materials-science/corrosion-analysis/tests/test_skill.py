"""Unit test for skill: corrosion-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_corrosion_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("corrosion-analysis")
    assert res["success"] is True
    assert res["validated"] is True
