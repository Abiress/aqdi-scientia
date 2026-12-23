"""Unit test for skill: planetary-surface-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_planetary_surface_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("planetary-surface-analysis")
    assert res["success"] is True
    assert res["validated"] is True
