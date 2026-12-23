"""Unit test for skill: research-novelty-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_research_novelty_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-novelty-assessment")
    assert res["success"] is True
    assert res["validated"] is True
