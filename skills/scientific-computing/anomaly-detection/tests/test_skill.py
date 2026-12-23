"""Unit test for skill: anomaly-detection."""

from core.skill_runtime.registry import SkillRegistry


def test_anomaly_detection() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("anomaly-detection")
    assert res["success"] is True
    assert res["validated"] is True
