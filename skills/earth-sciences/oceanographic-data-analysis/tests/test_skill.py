"""Unit test for skill: oceanographic-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_oceanographic_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("oceanographic-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
