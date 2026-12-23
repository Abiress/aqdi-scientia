"""Unit test for skill: variational-quantum-eigensolver."""

from core.skill_runtime.registry import SkillRegistry


def test_variational_quantum_eigensolver() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("variational-quantum-eigensolver")
    assert res["success"] is True
    assert res["validated"] is True
