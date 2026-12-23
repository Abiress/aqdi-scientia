"""Unit test for skill: quantum-field-theory-research."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_field_theory_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-field-theory-research")
    assert res["success"] is True
    assert res["validated"] is True
