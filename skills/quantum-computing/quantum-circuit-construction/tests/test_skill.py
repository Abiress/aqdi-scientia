"""Unit test for skill: quantum-circuit-construction."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_circuit_construction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-circuit-construction")
    assert res["success"] is True
    assert res["validated"] is True
