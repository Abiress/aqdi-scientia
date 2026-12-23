"""Unit test for skill: electrical-circuit-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_electrical_circuit_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("electrical-circuit-simulation")
    assert res["success"] is True
    assert res["validated"] is True
