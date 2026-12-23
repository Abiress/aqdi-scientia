"""Unit test for skill: open-research-knowledge-integration."""

from core.skill_runtime.registry import SkillRegistry


def test_open_research_knowledge_integration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("open-research-knowledge-integration")
    assert res["success"] is True
    assert res["validated"] is True
