"""Unit test for skill: scanning-probe-microscopy-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_scanning_probe_microscopy_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scanning-probe-microscopy-analysis")
    assert res["success"] is True
    assert res["validated"] is True
