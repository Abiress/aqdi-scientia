"""Unit test for skill: photometric-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_photometric_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("photometric-analysis")
    assert res["success"] is True
    assert res["validated"] is True
