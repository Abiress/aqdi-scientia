"""Unit test for skill: quantum-chemistry-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_chemistry_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-chemistry-simulation")
    assert res["success"] is True
    assert res["validated"] is True
