"""Unit test for skill: quantum-machine-learning."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_machine_learning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-machine-learning")
    assert res["success"] is True
    assert res["validated"] is True
