"""Unit test for skill: scientific-workflow-automation."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_workflow_automation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-workflow-automation")
    assert res["success"] is True
    assert res["validated"] is True
