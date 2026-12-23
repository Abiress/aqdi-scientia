"""Unit test for skill: decision-theory-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_decision_theory_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("decision-theory-analysis")
    assert res["success"] is True
    assert res["validated"] is True
