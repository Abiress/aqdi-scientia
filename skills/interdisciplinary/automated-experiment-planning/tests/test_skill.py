"""Unit test for skill: automated-experiment-planning."""

from core.skill_runtime.registry import SkillRegistry


def test_automated_experiment_planning() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("automated-experiment-planning")
    assert res["success"] is True
    assert res["validated"] is True
