"""Unit test for skill: cognitive-experiment-design."""

from core.skill_runtime.registry import SkillRegistry


def test_cognitive_experiment_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cognitive-experiment-design")
    assert res["success"] is True
    assert res["validated"] is True
