"""Unit test for skill: scientific-manuscript-drafting."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_manuscript_drafting() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-manuscript-drafting")
    assert res["success"] is True
    assert res["validated"] is True
