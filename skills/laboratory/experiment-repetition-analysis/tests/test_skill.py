"""Unit test for skill: experiment-repetition-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_experiment_repetition_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experiment-repetition-analysis")
    assert res["success"] is True
    assert res["validated"] is True
