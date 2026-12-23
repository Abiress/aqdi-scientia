"""Unit test for skill: hamiltonian-mechanics."""

from core.skill_runtime.registry import SkillRegistry


def test_hamiltonian_mechanics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("hamiltonian-mechanics")
    assert res["success"] is True
    assert res["validated"] is True
