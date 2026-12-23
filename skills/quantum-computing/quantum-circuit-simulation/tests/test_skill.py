"""Unit test for skill: quantum-circuit-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_circuit_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-circuit-simulation")
    assert res["success"] is True
    assert res["validated"] is True
