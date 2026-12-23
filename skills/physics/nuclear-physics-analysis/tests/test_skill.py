"""Unit test for skill: nuclear-physics-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_nuclear_physics_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("nuclear-physics-analysis")
    assert res["success"] is True
    assert res["validated"] is True
