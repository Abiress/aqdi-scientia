"""Unit test for skill: toxicology-literature-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_toxicology_literature_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("toxicology-literature-assessment")
    assert res["success"] is True
    assert res["validated"] is True
