"""Unit test for skill: atmospheric-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_atmospheric_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("atmospheric-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
