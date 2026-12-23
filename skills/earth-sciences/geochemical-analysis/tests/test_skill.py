"""Unit test for skill: geochemical-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_geochemical_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("geochemical-analysis")
    assert res["success"] is True
    assert res["validated"] is True
