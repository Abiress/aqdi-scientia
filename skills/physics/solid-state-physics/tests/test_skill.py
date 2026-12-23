"""Unit test for skill: solid-state-physics."""

from core.skill_runtime.registry import SkillRegistry


def test_solid_state_physics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("solid-state-physics")
    assert res["success"] is True
    assert res["validated"] is True
