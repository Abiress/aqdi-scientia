"""Unit test for skill: quantum-cryptography-research."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_cryptography_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-cryptography-research")
    assert res["success"] is True
    assert res["validated"] is True
