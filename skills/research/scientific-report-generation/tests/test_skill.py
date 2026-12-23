"""Unit test for skill: scientific-report-generation."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_report_generation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-report-generation")
    assert res["success"] is True
    assert res["validated"] is True
