"""Unit test for skill: quantum-error-correction."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_error_correction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-error-correction")
    assert res["success"] is True
    assert res["validated"] is True
