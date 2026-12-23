"""Unit test for skill: multi-physics-simulation-coordination."""

from core.skill_runtime.registry import SkillRegistry


def test_multi_physics_simulation_coordination() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("multi-physics-simulation-coordination")
    assert res["success"] is True
    assert res["validated"] is True
