"""Unit test for skill: semiconductor-device-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_semiconductor_device_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("semiconductor-device-analysis")
    assert res["success"] is True
    assert res["validated"] is True
