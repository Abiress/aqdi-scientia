"""Unit test for skill: quantum-state-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_state_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-state-analysis")
    assert res["success"] is True
    assert res["validated"] is True
