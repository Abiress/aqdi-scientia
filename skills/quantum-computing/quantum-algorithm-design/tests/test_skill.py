"""Unit test for skill: quantum-algorithm-design."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_algorithm_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-algorithm-design")
    assert res["success"] is True
    assert res["validated"] is True
