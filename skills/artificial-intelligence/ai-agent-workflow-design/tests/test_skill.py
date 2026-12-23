"""Unit test for skill: ai-agent-workflow-design."""

from core.skill_runtime.registry import SkillRegistry


def test_ai_agent_workflow_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ai-agent-workflow-design")
    assert res["success"] is True
    assert res["validated"] is True
