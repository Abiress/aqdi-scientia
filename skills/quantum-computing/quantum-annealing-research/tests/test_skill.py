"""Unit test for skill: quantum-annealing-research."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_annealing_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-annealing-research")
    assert res["success"] is True
    assert res["validated"] is True
