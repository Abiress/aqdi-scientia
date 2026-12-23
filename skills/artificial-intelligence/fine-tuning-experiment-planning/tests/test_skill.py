"""Unit test for skill: fine-tuning-experiment-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_fine_tuning_experiment_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fine-tuning-experiment-planning")
    assert res["success"] is True
    assert res["validated"] is True
