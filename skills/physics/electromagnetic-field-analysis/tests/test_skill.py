"""Unit test for skill: electromagnetic-field-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_electromagnetic_field_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("electromagnetic-field-analysis")
    assert res["success"] is True
    assert res["validated"] is True
