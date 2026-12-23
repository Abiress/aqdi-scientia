"""Unit test for skill: molecular-dynamics-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_molecular_dynamics_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("molecular-dynamics-simulation")
    assert res["success"] is True
    assert res["validated"] is True
