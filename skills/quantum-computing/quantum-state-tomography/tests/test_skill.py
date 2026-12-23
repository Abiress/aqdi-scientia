"""Unit test for skill: quantum-state-tomography."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_state_tomography() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-state-tomography")
    assert res["success"] is True
    assert res["validated"] is True
