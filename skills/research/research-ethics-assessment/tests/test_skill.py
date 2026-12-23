"""Unit test for skill: research-ethics-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_research_ethics_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-ethics-assessment")
    assert res["success"] is True
    assert res["validated"] is True
