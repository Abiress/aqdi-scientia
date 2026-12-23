"""Unit test for skill: metabolomics-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_metabolomics_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("metabolomics-analysis")
    assert res["success"] is True
    assert res["validated"] is True
