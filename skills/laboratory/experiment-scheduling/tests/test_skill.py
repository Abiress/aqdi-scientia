"""Unit test for skill: experiment-scheduling."""

from core.skill_runtime.registry import SkillRegistry


def test_experiment_scheduling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("experiment-scheduling")
    assert res["success"] is True
    assert res["validated"] is True
