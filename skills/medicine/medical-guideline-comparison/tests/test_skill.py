"""Unit test for skill: medical-guideline-comparison."""

from core.skill_runtime.registry import SkillRegistry


def test_medical_guideline_comparison() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("medical-guideline-comparison")
    assert res["success"] is True
    assert res["validated"] is True
