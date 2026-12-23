"""Unit test for skill: artifact-classification."""

from core.skill_runtime.registry import SkillRegistry


def test_artifact_classification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("artifact-classification")
    assert res["success"] is True
    assert res["validated"] is True
