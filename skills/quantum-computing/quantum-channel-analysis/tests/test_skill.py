"""Unit test for skill: quantum-channel-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_channel_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-channel-analysis")
    assert res["success"] is True
    assert res["validated"] is True
