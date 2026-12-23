"""Unit test for skill: research-methodology-design."""

from core.skill_runtime.registry import SkillRegistry


def test_research_methodology_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-methodology-design")
    assert res["success"] is True
    assert res["validated"] is True
