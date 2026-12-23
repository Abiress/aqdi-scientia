"""Unit test for skill: neural-dynamics-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_neural_dynamics_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neural-dynamics-simulation")
    assert res["success"] is True
    assert res["validated"] is True
