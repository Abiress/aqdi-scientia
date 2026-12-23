"""Unit test for skill: exoplanet-detection-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_exoplanet_detection_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("exoplanet-detection-analysis")
    assert res["success"] is True
    assert res["validated"] is True
