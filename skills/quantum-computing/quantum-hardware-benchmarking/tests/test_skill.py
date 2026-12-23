"""Unit test for skill: quantum-hardware-benchmarking."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_hardware_benchmarking() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-hardware-benchmarking")
    assert res["success"] is True
    assert res["validated"] is True
