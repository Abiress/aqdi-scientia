"""Unit test for skill: quantum-fourier-transform."""

from core.skill_runtime.registry import SkillRegistry


def test_quantum_fourier_transform() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("quantum-fourier-transform")
    assert res["success"] is True
    assert res["validated"] is True
