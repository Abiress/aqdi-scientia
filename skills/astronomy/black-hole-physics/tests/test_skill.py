"""Unit test for skill: black-hole-physics."""

from core.skill_runtime.registry import SkillRegistry


def test_black_hole_physics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("black-hole-physics")
    assert res["success"] is True
    assert res["validated"] is True
