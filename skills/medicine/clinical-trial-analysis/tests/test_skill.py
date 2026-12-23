"""Unit test for skill: clinical-trial-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_clinical_trial_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("clinical-trial-analysis")
    assert res["success"] is True
    assert res["validated"] is True
