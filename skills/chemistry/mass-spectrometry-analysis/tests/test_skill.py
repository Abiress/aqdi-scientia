"""Unit test for skill: mass-spectrometry-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_mass_spectrometry_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("mass-spectrometry-analysis")
    assert res["success"] is True
    assert res["validated"] is True
