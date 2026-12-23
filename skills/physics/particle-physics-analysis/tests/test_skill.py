"""Unit test for skill: particle-physics-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_particle_physics_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("particle-physics-analysis")
    assert res["success"] is True
    assert res["validated"] is True
