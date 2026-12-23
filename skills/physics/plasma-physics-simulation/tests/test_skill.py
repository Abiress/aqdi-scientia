"""Unit test for skill: plasma-physics-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_plasma_physics_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("plasma-physics-simulation")
    assert res["success"] is True
    assert res["validated"] is True
