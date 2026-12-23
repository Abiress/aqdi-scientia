"""Unit test for skill: research-question-formulation."""

from core.skill_runtime.registry import SkillRegistry


def test_research_question_formulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("research-question-formulation")
    assert res["success"] is True
    assert res["validated"] is True
