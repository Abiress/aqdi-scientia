"""Unit test for skill: ai-safety-evaluation."""

from core.skill_runtime.registry import SkillRegistry


def test_ai_safety_evaluation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ai-safety-evaluation")
    assert res["success"] is True
    assert res["validated"] is True
