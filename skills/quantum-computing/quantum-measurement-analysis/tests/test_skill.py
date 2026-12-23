"""Unit test for skill: quantum-measurement-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_measurement_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-measurement-analysis")
    assert res["success"] is True
    assert res["validated"] is True
