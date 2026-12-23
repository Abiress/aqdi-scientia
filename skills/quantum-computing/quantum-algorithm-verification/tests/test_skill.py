"""Unit test for skill: quantum-algorithm-verification."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_algorithm_verification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-algorithm-verification")
    assert res["success"] is True
    assert res["validated"] is True
