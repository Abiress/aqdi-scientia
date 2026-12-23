"""Unit test for skill: quantum-network-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_network_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-network-modelling")
    assert res["success"] is True
    assert res["validated"] is True
