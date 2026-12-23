"""Unit test for skill: quantum-approximate-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_approximate_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-approximate-optimization")
    assert res["success"] is True
    assert res["validated"] is True
