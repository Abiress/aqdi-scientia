"""Unit test for skill: clinical-data-quality-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_clinical_data_quality_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("clinical-data-quality-assessment")
    assert res["success"] is True
    assert res["validated"] is True
