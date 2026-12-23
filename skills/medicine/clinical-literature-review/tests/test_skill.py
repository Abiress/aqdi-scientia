"""Unit test for skill: clinical-literature-review."""

from core.skill_runtime.registry import SkillRegistry


def test_clinical_literature_review() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("clinical-literature-review")
    assert res["success"] is True
    assert res["validated"] is True
