"""Unit test for skill: cognitive-task-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_cognitive_task_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cognitive-task-analysis")
    assert res["success"] is True
    assert res["validated"] is True
