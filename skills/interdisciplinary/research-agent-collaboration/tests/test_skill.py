"""Unit test for skill: research-agent-collaboration."""

from core.skill_runtime.registry import SkillRegistry


def test_research_agent_collaboration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-agent-collaboration")
    assert res["success"] is True
    assert res["validated"] is True
