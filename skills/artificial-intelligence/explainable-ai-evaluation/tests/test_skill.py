"""Unit test for skill: explainable-ai-evaluation."""

from core.skill_runtime.registry import SkillRegistry


def test_explainable_ai_evaluation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("explainable-ai-evaluation")
    assert res["success"] is True
    assert res["validated"] is True
