"""Unit test for skill: meg-data-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_meg_data_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("meg-data-analysis")
    assert res["success"] is True
    assert res["validated"] is True
