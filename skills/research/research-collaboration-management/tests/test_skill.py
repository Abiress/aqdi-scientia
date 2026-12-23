"""Unit test for skill: research-collaboration-management."""

from core.skill_runtime.registry import SkillRegistry


def test_research_collaboration_management() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-collaboration-management")
    assert res["success"] is True
    assert res["validated"] is True
