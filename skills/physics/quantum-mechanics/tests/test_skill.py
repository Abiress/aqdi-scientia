"""Unit test for skill: quantum-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
