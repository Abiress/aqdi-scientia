"""Unit test for skill: proteomics-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_proteomics_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("proteomics-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
