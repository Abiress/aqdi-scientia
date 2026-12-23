"""Unit test for skill: chemical-spectroscopy-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_chemical_spectroscopy_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chemical-spectroscopy-analysis")
    assert res["success"] is True
    assert res["validated"] is True
