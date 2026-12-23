"""Unit test for skill: quantum-classical-hybrid-algorithms."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_classical_hybrid_algorithms() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-classical-hybrid-algorithms")
    assert res["success"] is True
    assert res["validated"] is True
