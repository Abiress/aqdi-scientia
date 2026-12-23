"""Unit test for skill: gravitational-wave-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_gravitational_wave_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("gravitational-wave-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
