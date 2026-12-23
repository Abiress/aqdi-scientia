"""Unit test for skill: research-gap-identification."""

from core.skill_runtime.registry import SkillRegistry


def test_research_gap_identification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-gap-identification")
    assert res["success"] is True
    assert res["validated"] is True
