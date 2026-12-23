"""Unit test for skill: quantum-chemistry-calculations."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_chemistry_calculations() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-chemistry-calculations")
    assert res["success"] is True
    assert res["validated"] is True
