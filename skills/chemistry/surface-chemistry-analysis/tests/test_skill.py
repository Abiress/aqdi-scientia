"""Unit test for skill: surface-chemistry-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_surface_chemistry_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("surface-chemistry-analysis")
    assert res["success"] is True
    assert res["validated"] is True
