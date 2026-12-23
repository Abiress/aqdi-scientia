"""Unit test for skill: quantum-gate-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_gate_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-gate-analysis")
    assert res["success"] is True
    assert res["validated"] is True
