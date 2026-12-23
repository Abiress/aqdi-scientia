"""Unit test for skill: quantum-entropy-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_entropy_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-entropy-analysis")
    assert res["success"] is True
    assert res["validated"] is True
