"""Unit test for skill: neural-network-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_neural_network_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neural-network-analysis")
    assert res["success"] is True
    assert res["validated"] is True
