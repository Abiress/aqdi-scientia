"""Unit test for skill: land-use-change-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_land_use_change_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("land-use-change-analysis")
    assert res["success"] is True
    assert res["validated"] is True
