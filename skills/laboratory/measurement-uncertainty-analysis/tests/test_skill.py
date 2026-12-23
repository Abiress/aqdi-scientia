"""Unit test for skill: measurement-uncertainty-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_measurement_uncertainty_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("measurement-uncertainty-analysis")
    assert res["success"] is True
    assert res["validated"] is True
