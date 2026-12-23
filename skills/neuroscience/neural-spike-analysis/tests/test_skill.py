"""Unit test for skill: neural-spike-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_neural_spike_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neural-spike-analysis")
    assert res["success"] is True
    assert res["validated"] is True
