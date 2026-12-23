"""Unit test for skill: neuropsychological-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_neuropsychological_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neuropsychological-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
