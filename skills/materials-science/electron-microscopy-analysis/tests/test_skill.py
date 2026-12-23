"""Unit test for skill: electron-microscopy-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_electron_microscopy_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("electron-microscopy-analysis")
    assert res["success"] is True
    assert res["validated"] is True
