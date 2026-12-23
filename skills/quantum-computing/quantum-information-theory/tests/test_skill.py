"""Unit test for skill: quantum-information-theory."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_information_theory() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-information-theory")
    assert res["success"] is True
    assert res["validated"] is True
