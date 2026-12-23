"""Unit test for skill: surface-morphology-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_surface_morphology_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("surface-morphology-analysis")
    assert res["success"] is True
    assert res["validated"] is True
