"""Unit test for skill: computational-fluid-dynamics."""

from core.skill_runtime.registry import SkillRegistry


def test_computational_fluid_dynamics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("computational-fluid-dynamics")
    assert res["success"] is True
    assert res["validated"] is True
