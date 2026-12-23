"""Unit test for skill: epigenetic-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_epigenetic_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("epigenetic-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
