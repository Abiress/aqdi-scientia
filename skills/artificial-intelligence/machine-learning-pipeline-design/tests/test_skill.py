"""Unit test for skill: machine-learning-pipeline-design."""

from core.skill_runtime.registry import SkillRegistry


def test_machine_learning_pipeline_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("machine-learning-pipeline-design")
    assert res["success"] is True
    assert res["validated"] is True
