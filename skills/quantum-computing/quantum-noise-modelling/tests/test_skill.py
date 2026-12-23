"""Unit test for skill: quantum-noise-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_noise_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-noise-modelling")
    assert res["success"] is True
    assert res["validated"] is True
