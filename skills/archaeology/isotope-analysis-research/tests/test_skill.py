"""Unit test for skill: isotope-analysis-research."""

from core.skill_runtime.registry import SkillRegistry


def test_isotope_analysis_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("isotope-analysis-research")
    assert res["success"] is True
    assert res["validated"] is True
