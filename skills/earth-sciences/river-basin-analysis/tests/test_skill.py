"""Unit test for skill: river-basin-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_river_basin_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("river-basin-analysis")
    assert res["success"] is True
    assert res["validated"] is True
