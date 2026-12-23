"""Unit test for skill: fmri-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_fmri_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fmri-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
