"""Unit test for skill: chromatography-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_chromatography_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chromatography-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
