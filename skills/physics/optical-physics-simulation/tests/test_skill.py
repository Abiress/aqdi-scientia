"""Unit test for skill: optical-physics-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_optical_physics_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("optical-physics-simulation")
    assert res["success"] is True
    assert res["validated"] is True
